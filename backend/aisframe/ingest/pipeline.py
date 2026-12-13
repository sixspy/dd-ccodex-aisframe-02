"""VDM 文本摄入管线（aisframe-02：分片序号跳变禁拼装升航迹）。

一条多片 VDM 流的「可观测航迹账实落账结局」只有两种，且由站内拍板的口径
唯一决定，同一份录波不会既进正式册又进草稿廊：

- 甲 batch_reject：批次内检出分片序号跳号断层，整批分片连坐作废，
  正式航迹册零增，且同批单帧也不放行。
- 乙 quarantine_draft：跳号分片剥入拼装草稿廊留证计数（永不齐套），
  同批中序号连续且校验全过的合规多片电文照常升入正式航迹册，
  正式账与草稿账互不串扰。

拼装器本身只认严格连续的序号；齐套（DONE）是升册的唯一门票。
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field

from aisframe.armoring.pipeline import armor_pipeline
from aisframe.fields.decoder import decode_common, validate_ranges
from aisframe.settings import FRAG_MAX_FRAGMENTS, FRAG_SKIP_POLICY_LABELS
from aisframe.store.repos import (
    AssemblyDraftRepo,
    GapBatchRepo,
    IngestRepo,
    MemoryHighWaterRepo,
    MessageRepo,
    PolicyRepo,
    SlotRepo,
    StreamLedgerRepo,
    TrackRepo,
    record_ledger_stat,
    stream_fingerprint,
)
from aisframe.store.sqlite_store import SqliteStore
from aisframe.vdm.parser import VdmLine, parse_vdm_line
from aisframe.vdm.reassembler import DONE, QUARANTINE, VdmReassembler


@dataclass
class IngestOutcome:
    job_key: str
    line_count: int
    ok_count: int
    fail_count: int
    notes: list[str]
    policy: str = ""
    policy_label: str = ""
    outcome_kind: str = ""
    voided: bool = False
    gap_streams: int = 0
    formal_added: int = 0
    draft_added: int = 0
    quarantined_streams: int = 0
    duplicate_streams: int = 0
    pending_streams: int = 0
    gap_details: list[dict] = field(default_factory=list)
    memory: dict = field(default_factory=dict)


@dataclass
class _Entry:
    index: int
    raw: str
    parsed: VdmLine | None
    crc_ok: bool
    crc_message: str


@dataclass
class _StreamScan:
    seq_key: str
    channel: str
    total: int
    entries: list[_Entry] = field(default_factory=list)
    gap: bool = False
    duplicate: bool = False
    incomplete: bool = False
    reason: str = ""
    gap_at: int = 0
    expected: int = 0
    prior_parts: list[int] = field(default_factory=list)
    crc_bad: int = 0


def _engine_for(store: SqliteStore) -> VdmReassembler:
    with store.lock:
        engine = getattr(store, "_frag_engine", None)
        if engine is None:
            engine = VdmReassembler()
            store._frag_engine = engine
        return engine


def _stream_key(seq_id: str, channel: str, total: int) -> str:
    return f"{(seq_id or '').strip() or '-'}:{channel}:{total}"


def _epoch_second(seq_key: str) -> int:
    digest = hashlib.sha256(seq_key.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % 86400


class IngestPipeline:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store
        self.reassembler = _engine_for(store)

    # ------------------------------------------------------------------
    # 入口
    # ------------------------------------------------------------------
    def run(
        self,
        operator_id: int,
        source_name: str,
        text: str,
        strict_crc: bool = True,
        operator_name: str = "",
    ) -> IngestOutcome:
        with self.store.lock:
            return self._run_locked(
                operator_id, source_name, text, strict_crc, operator_name
            )

    def _run_locked(
        self,
        operator_id: int,
        source_name: str,
        text: str,
        strict_crc: bool,
        operator_name: str,
    ) -> IngestOutcome:
        ingest_repo = IngestRepo(self.store)
        draft_repo = AssemblyDraftRepo(self.store)
        policy_repo = PolicyRepo(self.store)
        policy = policy_repo.current()
        policy_key = str(policy["policy"])
        policy_label = FRAG_SKIP_POLICY_LABELS[policy_key]

        job_key = ingest_repo.create_job(operator_id, source_name)
        raw_lines = [ln for ln in text.splitlines() if ln.strip()]
        entries = [self._prepare_line(i, raw, strict_crc) for i, raw in enumerate(raw_lines)]
        notes: list[str] = []

        scans, singles = self._scan_batch(entries)
        gap_scans = [scan for scan in scans if scan.gap]
        gap_streams = len(gap_scans)

        outcome = IngestOutcome(
            job_key=job_key,
            line_count=len(raw_lines),
            ok_count=0,
            fail_count=0,
            notes=notes,
            policy=policy_key,
            policy_label=policy_label,
            gap_streams=gap_streams,
        )

        if gap_scans and policy_key == "batch_reject":
            self._apply_batch_reject(job_key, entries, scans, draft_repo, outcome, notes)
        else:
            self._apply_streams(
                job_key, entries, scans, singles, draft_repo, policy_key, strict_crc, outcome, notes
            )

        if outcome.gap_streams:
            GapBatchRepo(self.store).record(
                job_key, policy_key, outcome.gap_streams, outcome.formal_added
            )

        memory = MemoryHighWaterRepo(self.store).observe(
            self.reassembler.peak_buckets, self.reassembler.peak_parts
        )
        record_ledger_stat(self.store, self.reassembler)
        outcome.memory = {
            "peak_buckets": int(memory["peak_buckets"]),
            "peak_parts": int(memory["peak_parts"]),
            "cap_buckets": int(memory["cap_buckets"]),
            "cap_parts": int(memory["cap_parts"]),
            "within_cap": bool(memory["within_cap"]),
        }
        if not outcome.memory["within_cap"]:
            notes.append("拼装缓冲越当班上限")

        ingest_repo.finish_job(job_key, outcome.line_count, outcome.ok_count, outcome.fail_count)
        outcome.notes = outcome.notes[:20]
        return outcome

    # ------------------------------------------------------------------
    # 批次预扫描：先给出每条多片流的定序结论，再决定落账口径
    # ------------------------------------------------------------------
    def _prepare_line(self, index: int, raw: str, strict_crc: bool) -> _Entry:
        parsed = parse_vdm_line(raw)
        if parsed is None:
            return _Entry(index, raw, None, False, "无法解析行")
        crc = armor_pipeline(raw, parsed.payload, strict_crc=strict_crc)
        return _Entry(index, raw, parsed, crc.ok, crc.message)

    def _scan_batch(self, entries: list[_Entry]) -> tuple[list[_StreamScan], list[_Entry]]:
        scans: dict[str, _StreamScan] = {}
        singles: list[_Entry] = []
        for entry in entries:
            parsed = entry.parsed
            if parsed is None:
                continue
            if parsed.total_frag <= 1:
                singles.append(entry)
                continue
            key = _stream_key(parsed.seq_id, parsed.channel, parsed.total_frag)
            scan = scans.get(key)
            if scan is None:
                scan = _StreamScan(key, parsed.channel, parsed.total_frag)
                scan.prior_parts = self.reassembler.parts_seen(key)
                scans[key] = scan
            scan.entries.append(entry)
        for scan in scans.values():
            self._evaluate_stream(scan)
            if not scan.gap and not scan.duplicate:
                covered = sorted(
                    e.parsed.frag_num
                    for e in scan.entries
                    if e.parsed is not None and e.crc_ok
                )
                if not scan.prior_parts and covered != list(range(1, scan.total + 1)):
                    # 批次内未齐套：留作在途，不算跳号，也不升册
                    scan.incomplete = True
        return list(scans.values()), singles

    def _evaluate_stream(self, scan: _StreamScan) -> None:
        """批次内定序：只认严格连续；跳号/断头即判 gap，环内重复单独记。"""
        valid_nums = [
            e.parsed.frag_num
            for e in scan.entries
            if e.parsed is not None and e.crc_ok
        ]
        if scan.total <= 0 or scan.total > FRAG_MAX_FRAGMENTS:
            scan.gap = True
            scan.reason = "分片总数越界"
            scan.expected = 1
            scan.gap_at = valid_nums[0] if valid_nums else 0
            return
        prior_next = (max(scan.prior_parts) + 1) if scan.prior_parts else 1
        base = 0
        if scan.prior_parts:
            if valid_nums and valid_nums[0] == prior_next:
                base = max(scan.prior_parts)  # 接续在途流，继续按序收片
            elif valid_nums:
                # 在途流已有前序分片，却收到不接续的分片：按跳号断层处理
                scan.gap = True
                scan.reason = "分片序号跳变"
                scan.expected = prior_next
                scan.gap_at = valid_nums[0]
                return
        expected = base + 1
        seen: set[int] = set()
        for entry in scan.entries:
            parsed = entry.parsed
            assert parsed is not None
            if not entry.crc_ok:
                scan.crc_bad += 1
                continue
            num = parsed.frag_num
            if num <= 0 or num > scan.total:
                scan.gap = True
                scan.reason = "分片序号越界"
                scan.expected = expected
                scan.gap_at = num
                return
            if num in seen:
                scan.duplicate = True
                scan.reason = scan.reason or "重复分片"
                continue
            if num != expected:
                scan.gap = True
                scan.reason = "分片序号跳变"
                scan.expected = expected
                scan.gap_at = num
                return
            seen.add(num)
            expected += 1

    # ------------------------------------------------------------------
    # 甲：整批连坐作废
    # ------------------------------------------------------------------
    def _apply_batch_reject(
        self,
        job_key: str,
        entries: list[_Entry],
        scans: list[_StreamScan],
        draft_repo: AssemblyDraftRepo,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        outcome.voided = True
        outcome.outcome_kind = "batch_reject_zero_formal"
        bad = sum(1 for e in entries if e.parsed is not None)
        outcome.fail_count += bad
        unparsed = sum(1 for e in entries if e.parsed is None)
        outcome.fail_count += unparsed
        for entry in entries:
            if entry.parsed is None:
                notes.append(f"无法解析行: {entry.raw[:40]}")
        for scan in scans:
            # 先让共享拼装器过一遍，令缓冲高水位与拒收计数如实；随后整批作废
            for entry in scan.entries:
                if entry.parsed is not None and entry.crc_ok:
                    self.reassembler.ingest(entry.parsed)
            self.reassembler.drop_stream(scan.seq_key)
            gap = scan.gap
            status = "batch_reject_voided"
            detail = {
                "reason": "同批连坐作废",
                "expected": scan.expected,
                "gap_at": scan.gap_at,
                "voided_by": "batch_reject",
                "policy": "batch_reject",
            }
            if gap:
                status = "batch_reject_gap"
                detail["reason"] = scan.reason
                outcome.gap_details.append(
                    {
                        "seq_key": scan.seq_key,
                        "channel": scan.channel,
                        "total_frag": scan.total,
                        "expected": scan.expected,
                        "gap_at": scan.gap_at,
                        "reason": scan.reason,
                        "status": status,
                    }
                )
            draft_repo.record(
                seq_key=scan.seq_key,
                channel=scan.channel,
                total_frag=scan.total,
                expected_num=scan.expected,
                gap_at=scan.gap_at,
                arrived=len(scan.entries) + len(scan.prior_parts),
                status=status,
                detail=detail,
                complete=False,
            )
            outcome.quarantined_streams += 1
        notes.append(
            f"批次检出 {outcome.gap_streams} 条跳号断片，按甲口径整批连坐作废，正式航迹册零增"
        )
        outcome.formal_added = 0
        outcome.draft_added = 0

    # ------------------------------------------------------------------
    # 乙（以及无跳号的普通批次）：合规流逐条定案
    # ------------------------------------------------------------------
    def _apply_streams(
        self,
        job_key: str,
        entries: list[_Entry],
        scans: list[_StreamScan],
        singles: list[_Entry],
        draft_repo: AssemblyDraftRepo,
        policy_key: str,
        strict_crc: bool,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        outcome.outcome_kind = (
            "quarantine_gap_formal_added" if outcome.gap_streams else "clean_batch_formal_added"
        )
        for entry in entries:
            if entry.parsed is None:
                outcome.fail_count += 1
                notes.append(f"无法解析行: {entry.raw[:40]}")

        for scan in scans:
            if scan.gap:
                # 先让共享拼装器逐行过一遍，令其当班观测（缓冲峰值/拒收计数）如实；
                # 跳号分片由它自证不进齐套，随后整条流作废落草稿廊。
                for entry in scan.entries:
                    if entry.parsed is not None and entry.crc_ok:
                        self.reassembler.ingest(entry.parsed)
                self.reassembler.drop_stream(scan.seq_key)
                self._record_quarantine(scan, draft_repo, outcome, notes)
                continue
            self._consume_compliant_stream(scan, draft_repo, strict_crc, outcome, notes)

        for entry in singles:
            self._consume_single(entry, strict_crc, outcome, notes)

        outcome.quarantined_streams = outcome.gap_streams
        if outcome.gap_streams:
            notes.append(
                f"{outcome.gap_streams} 条跳号断片已剥入草稿廊留证，正式册与草稿账分账"
            )

    def _record_quarantine(
        self,
        scan: _StreamScan,
        draft_repo: AssemblyDraftRepo,
        outcome: IngestOutcome,
        notes: list[str],
        count_lines: bool = True,
    ) -> None:
        bad_lines = sum(1 for e in scan.entries if not e.crc_ok and e.parsed is not None)
        if count_lines:
            outcome.fail_count += len(scan.entries)
        detail = {
            "reason": scan.reason,
            "expected": scan.expected,
            "gap_at": scan.gap_at,
            "prior_parts": scan.prior_parts,
            "batch_lines": len(scan.entries),
            "crc_bad": scan.crc_bad,
        }
        draft_repo.record(
            seq_key=scan.seq_key,
            channel=scan.channel,
            total_frag=scan.total,
            expected_num=scan.expected,
            gap_at=scan.gap_at,
            arrived=len(scan.entries) + len(scan.prior_parts),
            status="quarantine",
            detail=detail,
            complete=False,
        )
        outcome.gap_details.append(
            {
                "seq_key": scan.seq_key,
                "channel": scan.channel,
                "total_frag": scan.total,
                "expected": scan.expected,
                "gap_at": scan.gap_at,
                "reason": scan.reason,
                "status": "quarantine",
            }
        )
        notes.append(
            f"{scan.reason}：{scan.seq_key} 期望分片 {scan.expected}，实收 {scan.gap_at}，"
            f"剥入跳号草稿廊（未齐套，禁升册）"
        )
        if bad_lines:
            notes.append(f"{scan.seq_key} 含 {bad_lines} 条校验未过分片，一并留证")

    def _consume_compliant_stream(
        self,
        scan: _StreamScan,
        draft_repo: AssemblyDraftRepo,
        strict_crc: bool,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        report = None
        for entry in scan.entries:
            parsed = entry.parsed
            assert parsed is not None
            if not entry.crc_ok:
                # 校验未过的分片不得进拼装器，也不得顶替合格分片凑齐套
                outcome.fail_count += 1
                notes.append(f"校验不一致: {entry.raw[:40]}")
                continue
            report = self.reassembler.ingest(parsed)
            if report.outcome == DONE:
                break
            if report.outcome == QUARANTINE:
                break
        if scan.duplicate:
            outcome.fail_count += 1
            notes.append(f"重复分片：{scan.seq_key} 环内重复，按原片去重")
        if report is None:
            if not scan.incomplete:
                return
            # 全部分片均未过校验：整条流不得升册，落草稿留证（逐行失败已计过）
            scan.gap = True
            scan.reason = "分片校验全数未过"
            scan.expected = 1
            scan.gap_at = 0
            outcome.gap_streams += 1
            self._record_quarantine(scan, draft_repo, outcome, notes, count_lines=False)
            return
        if report.outcome == QUARANTINE:
            # 预扫描未判跳号但共享桶在途序号仍冲突，按草稿廊留证，绝不升册
            outcome.fail_count += 1
            if report.evidence:
                ev = report.evidence
                draft_repo.record(
                    seq_key=str(ev["seq_key"]),
                    channel=str(ev["channel"]),
                    total_frag=int(ev["total_frag"]),
                    expected_num=int(ev["expected"]),
                    gap_at=int(ev["gap_at"]),
                    arrived=int(ev["arrived"]),
                    status="quarantine",
                    detail=ev,
                    complete=False,
                )
                outcome.gap_details.append(ev)
                outcome.gap_streams += 1
                outcome.quarantined_streams += 1
            notes.append(report.message)
            return
        if report.outcome == DONE and report.can_promote:
            self._promote(report, parsed_channel=scan.channel, strict_crc=strict_crc,
                          draft_repo=draft_repo, outcome=outcome, notes=notes)
            return
        if report.outcome == "pending":
            outcome.pending_streams += 1
            notes.append(report.message)
            return
        outcome.fail_count += 1
        notes.append(report.message)

    def _consume_single(
        self,
        entry: _Entry,
        strict_crc: bool,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        parsed = entry.parsed
        assert parsed is not None
        if not entry.crc_ok:
            outcome.fail_count += 1
            notes.append(f"校验不一致: {entry.raw[:40]}")
            return
        if parsed.total_frag != 1 or parsed.frag_num != 1:
            # 单帧却序号/总数异常：畸形，不进正式册
            outcome.fail_count += 1
            notes.append(f"单帧分片序号异常: {entry.raw[:40]}")
            return
        armor = armor_pipeline(entry.raw, parsed.payload, strict_crc=False)
        if not armor.ok:
            outcome.fail_count += 1
            notes.append(armor.message)
            return
        decoded = self._decode_or_fail(armor.payload, outcome, notes)
        if decoded is None:
            return
        single_key = _stream_key(parsed.seq_id, parsed.channel, 1)
        fingerprint = stream_fingerprint(single_key, [entry.raw])
        ledger = StreamLedgerRepo(self.store)
        if not ledger.claim(fingerprint, single_key, "single", outcome.job_key):
            outcome.duplicate_streams += 1
            outcome.fail_count += 1
            notes.append("重复流已登记，跳过落账")
            return
        self._commit_message(
            seq_key=single_key,
            channel=parsed.channel,
            payload=armor.payload,
            decoded=decoded,
            strict_crc=strict_crc,
            draft_repo=None,
            outcome=outcome,
            notes=notes,
        )

    def _promote(
        self,
        report,
        parsed_channel: str,
        strict_crc: bool,
        draft_repo: AssemblyDraftRepo,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        armor = armor_pipeline("", report.armored, strict_crc=False)
        if not armor.ok:
            outcome.fail_count += 1
            notes.append(armor.message)
            return
        decoded = self._decode_or_fail(armor.payload, outcome, notes)
        if decoded is None:
            return
        fragments = report.fragments or []
        fingerprint = stream_fingerprint(report.seq_key, fragments)
        ledger = StreamLedgerRepo(self.store)
        if not ledger.claim(fingerprint, report.seq_key, "complete", outcome.job_key):
            outcome.duplicate_streams += 1
            outcome.fail_count += 1
            notes.append("重复流已登记，跳过升册")
            return
        self._commit_message(
            seq_key=report.seq_key,
            channel=parsed_channel,
            payload=armor.payload,
            decoded=decoded,
            strict_crc=strict_crc,
            draft_repo=draft_repo,
            outcome=outcome,
            notes=notes,
        )

    @staticmethod
    def _decode_or_fail(payload: bytes, outcome: IngestOutcome, notes: list[str]) -> dict | None:
        try:
            return decode_common(payload)
        except (IndexError, ValueError):
            outcome.fail_count += 1
            notes.append("比特场抽取失败：载荷过短")
            return None

    def _commit_message(
        self,
        seq_key: str,
        channel: str,
        payload: bytes,
        decoded: dict,
        strict_crc: bool,
        draft_repo: AssemblyDraftRepo | None,
        outcome: IngestOutcome,
        notes: list[str],
    ) -> None:
        issues = validate_ranges(decoded, strict=strict_crc)
        status = "ok" if not issues else "warn"
        if issues:
            notes.extend(issues)
        msg_repo = MessageRepo(self.store)
        track_repo = TrackRepo(self.store)
        slot_repo = SlotRepo(self.store)
        mmsi = int(decoded.get("mmsi") or 0)
        mt = int(decoded.get("message_type") or 0)
        # 拼装齐套且分片校验全过的电文升入正式航迹册；字段告警只改状态，不降层。
        layer = "formal"
        msg_repo.insert_message(
            outcome.job_key,
            seq_key,
            channel,
            decoded.get("message_type"),
            decoded.get("mmsi"),
            payload,
            decoded,
            status,
            source_seq=seq_key,
        )
        epoch_second = _epoch_second(seq_key)
        slot_repo.upsert(f"{epoch_second}:{channel}", mmsi, mt, "occupied")
        point_label = f"slot-{epoch_second}"
        track_repo.insert_point(
            mmsi,
            layer,
            decoded.get("latitude"),
            decoded.get("longitude"),
            decoded.get("sog_knots"),
            decoded.get("cog_deg"),
            point_label,
            source_seq=seq_key,
        )
        if layer == "formal":
            outcome.formal_added += 1
        else:
            outcome.draft_added += 1
        outcome.ok_count += 1
        if draft_repo is not None and layer == "formal":
            total = 0
            parts = seq_key.rsplit(":", 1)
            if len(parts) == 2 and parts[1].isdigit():
                total = int(parts[1])
            draft_repo.record(
                seq_key=seq_key,
                channel=channel,
                total_frag=total,
                expected_num=0,
                gap_at=0,
                arrived=total,
                status="complete",
                detail={"layer": "formal", "status": status},
                complete=True,
            )
