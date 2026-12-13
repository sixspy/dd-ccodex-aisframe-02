"""VDM 分片拼装（aisframe-02：分片序号跳变禁拼装）。

职责边界：
- 只在「分片总数一致、信道一致、分片序号严格连续、无重复」时才把分片收进
  同一个装配桶；任何跳号/断号分片一律拒收，绝不把残缺半截标成完成。
- 跳号断片不是静默丢弃：它被剥成「跳号草稿」证据（quarantine），记录序号
  断层位置与已到分片计数，供拼装状态灯与草稿廊留证。草稿永不计入齐套。
- 内存当班上限：未齐套桶数、总分片数、单桶分片数、单流分片总数、桶存活时长
  均设有硬上限；超限只做淘汰/拒收，不无界增长。高频跳号碎片风暴下，占用的
  装配缓冲始终由 settings 中的上限封顶。
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field

from aisframe.settings import (
    FRAG_BUCKET_TTL_SECONDS,
    FRAG_MAX_FRAGMENTS,
    FRAG_MAX_PARTS_PER_BUCKET,
    FRAG_MAX_PENDING_BUCKETS,
    FRAG_MAX_PENDING_PARTS,
    FRAG_MAX_QUARANTINE_STREAMS,
)
from aisframe.vdm.parser import VdmLine

# 报告去向
DONE = "done"                 # 齐套拼装完成（唯一可升册去向）
PENDING = "pending"           # 合规在途，等待后续分片
QUARANTINE = "quarantine"     # 跳号断片，剥入草稿廊留证
REJECT = "reject"             # 其它畸形（总数不一致 / 信道中途变 / 重复 / 超限）


@dataclass
class FragmentBucket:
    seq_key: str
    total: int
    parts: dict[int, VdmLine] = field(default_factory=dict)
    channel: str = ""
    created_at: float = field(default_factory=time.monotonic)
    broken: bool = False

    def next_expected(self) -> int:
        return (max(self.parts) + 1) if self.parts else 1

    def has_gap(self) -> bool:
        """已收分片之间是否存在序号空洞（不含尾部未到）。"""
        if not self.parts:
            return False
        nums = sorted(self.parts)
        return nums != list(range(1, len(nums) + 1))

    def complete(self) -> bool:
        if self.total <= 0 or self.broken:
            return False
        return sorted(self.parts) == list(range(1, self.total + 1))

    def merged_payload(self) -> str:
        return "".join(self.parts[idx].payload for idx in sorted(self.parts))

    def merged_fill_bits(self) -> int:
        if not self.parts:
            return 0
        return self.parts[max(self.parts)].fill_bits


@dataclass
class ReassemblyReport:
    ok: bool
    message: str
    seq_key: str
    armored: str
    fill_bits: int
    outcome: str = REJECT
    frag_num: int = 0
    total_frag: int = 0
    expected_num: int = 0
    arrived: int = 0
    channel: str = ""
    evidence: dict | None = None
    fragments: list[str] | None = None

    @property
    def can_promote(self) -> bool:
        """只有真正齐套完成的装配才允许升入正式航迹册。"""
        return self.ok and self.outcome == DONE


@dataclass
class QuarantineStream:
    """跳号草稿：一条被剥出的畸形多片流留证。"""

    seq_key: str
    channel: str
    total: int
    first_frag: int
    gap_at: int
    expected: int
    arrived: int
    parts_seen: int
    reason: str
    lines: list[str] = field(default_factory=list)
    updated_at: float = field(default_factory=time.monotonic)

    def to_dict(self) -> dict:
        return {
            "seq_key": self.seq_key,
            "channel": self.channel,
            "total_frag": self.total,
            "first_frag": self.first_frag,
            "gap_at": self.gap_at,
            "expected": self.expected,
            "arrived": self.arrived,
            "parts_seen": self.parts_seen,
            "reason": self.reason,
            "lines": list(self.lines),
            "updated_at": self.updated_at,
        }


class VdmReassembler:
    """有界拼装器：拒绝跳号断片、留下草稿证据、绝不假完成。"""

    def __init__(
        self,
        max_buckets: int = FRAG_MAX_PENDING_BUCKETS,
        max_parts: int = FRAG_MAX_PENDING_PARTS,
        bucket_ttl: float = FRAG_BUCKET_TTL_SECONDS,
        clock=time.monotonic,
    ) -> None:
        self._buckets: dict[str, FragmentBucket] = {}
        self._quarantine: dict[str, QuarantineStream] = {}
        self._max_buckets = max(1, int(max_buckets))
        self._max_parts = max(1, int(max_parts))
        self._ttl = float(bucket_ttl)
        self._clock = clock
        self.peak_buckets = 0
        self.peak_parts = 0
        self.evicted_buckets = 0
        self.rejected_total = 0
        self.quarantined_total = 0

    # -- 内部：有界维护 -------------------------------------------------
    def _pending_parts(self) -> int:
        return sum(len(b.parts) for b in self._buckets.values())

    def _sweep(self) -> None:
        now = self._clock()
        expired = [
            key for key, bucket in self._buckets.items() if now - bucket.created_at > self._ttl
        ]
        for key in expired:
            self._buckets.pop(key, None)
            self.evicted_buckets += 1

    def _evict_oldest(self) -> bool:
        if not self._buckets:
            return False
        oldest = min(self._buckets, key=lambda k: self._buckets[k].created_at)
        self._buckets.pop(oldest, None)
        self.evicted_buckets += 1
        return True

    def _reserve_slot(self) -> None:
        """为新桶腾出内存空间：先清过期，再按存活时长淘汰最旧桶。"""
        while len(self._buckets) >= self._max_buckets:
            if not self._evict_oldest():
                break

    def _remember_quarantine(self, stream: QuarantineStream) -> None:
        existing = self._quarantine.get(stream.seq_key)
        if existing is not None:
            merged = sorted(set(existing.lines) | set(stream.lines))
            stream.lines = merged[-16:]
            stream.first_frag = min(existing.first_frag, stream.first_frag)
            stream.parts_seen = max(existing.parts_seen, stream.parts_seen)
        self._quarantine[stream.seq_key] = stream
        while len(self._quarantine) > FRAG_MAX_QUARANTINE_STREAMS:
            oldest = min(self._quarantine, key=lambda k: self._quarantine[k].updated_at)
            self._quarantine.pop(oldest, None)
        self.quarantined_total += 1

    # -- 对外：摄入一行 -------------------------------------------------
    def ingest(self, line: VdmLine) -> ReassemblyReport:
        self._sweep()
        seq_id = line.seq_id.strip() or "-"
        key = f"{seq_id}:{line.channel}:{line.total_frag}"
        base = dict(
            seq_key=key,
            frag_num=line.frag_num,
            total_frag=line.total_frag,
            channel=line.channel,
        )
        if line.total_frag <= 0 or line.total_frag > FRAG_MAX_FRAGMENTS:
            return self._reject(base, "分片总数越界", 0, 0)
        if line.frag_num <= 0 or line.frag_num > line.total_frag:
            return self._reject(base, "分片序号越界", 0, 0)

        bucket = self._buckets.get(key)
        if bucket is not None:
            if bucket.total != line.total_frag:
                return self._reject(base, "分片总数不一致", bucket.next_expected(), len(bucket.parts))
            if bucket.channel and bucket.channel != line.channel:
                return self._reject(base, "信道中途变", bucket.next_expected(), len(bucket.parts))
            if line.frag_num in bucket.parts:
                return self._reject(base, "重复分片", bucket.next_expected(), len(bucket.parts))
            expected = bucket.next_expected()
            if line.frag_num != expected:
                # 跳号断层：整条桶作废进草稿廊，绝不再拼
                bucket.broken = True
                self._buckets.pop(key, None)
                return self._quarantine_line(
                    base,
                    bucket,
                    reason="分片序号跳变",
                    gap_at=line.frag_num,
                    expected=expected,
                    offending=line,
                )
            if len(bucket.parts) >= min(FRAG_MAX_PARTS_PER_BUCKET, bucket.total):
                return self._reject(base, "单流分片超上限", expected, len(bucket.parts))
            if self._pending_parts() >= self._max_parts:
                self._evict_oldest()
            bucket.parts[line.frag_num] = line
            self._track_peak()
            if bucket.complete():
                armored = bucket.merged_payload()
                fill = bucket.merged_fill_bits()
                fragments = [bucket.parts[idx].raw for idx in sorted(bucket.parts)]
                self._buckets.pop(key, None)
                return ReassemblyReport(
                    True,
                    "拼装完成",
                    key,
                    armored,
                    fill,
                    outcome=DONE,
                    frag_num=line.frag_num,
                    total_frag=line.total_frag,
                    expected_num=expected + 1,
                    arrived=line.total_frag,
                    channel=line.channel,
                    fragments=fragments,
                )
            return ReassemblyReport(
                False,
                f"等待分片 {len(bucket.parts)}/{bucket.total}",
                key,
                "",
                0,
                outcome=PENDING,
                frag_num=line.frag_num,
                total_frag=line.total_frag,
                expected_num=bucket.next_expected(),
                arrived=len(bucket.parts),
                channel=line.channel,
            )

        # 新桶：只接受序号 1 起头；否则即视为断头跳号
        if line.frag_num != 1:
            empty = FragmentBucket(seq_key=key, total=line.total_frag, channel=line.channel)
            empty.created_at = self._clock()
            report = self._quarantine_line(
                base,
                empty,
                reason="分片序号跳变",
                gap_at=line.frag_num,
                expected=1,
                offending=line,
            )
            # 断头跳号也计入当班缓冲峰值观测，便于核对内存上限
            self._track_peak()
            return report
        self._reserve_slot()
        if self._pending_parts() + 1 > self._max_parts:
            self._evict_oldest()
        bucket = FragmentBucket(seq_key=key, total=line.total_frag, channel=line.channel)
        bucket.created_at = self._clock()
        bucket.parts[1] = line
        self._buckets[key] = bucket
        self._track_peak()
        if bucket.complete():
            armored = bucket.merged_payload()
            fill = bucket.merged_fill_bits()
            fragments = [bucket.parts[1].raw]
            self._buckets.pop(key, None)
            return ReassemblyReport(
                True,
                "拼装完成",
                key,
                armored,
                fill,
                outcome=DONE,
                frag_num=1,
                total_frag=line.total_frag,
                expected_num=2,
                arrived=1,
                channel=line.channel,
                fragments=fragments,
            )
        return ReassemblyReport(
            False,
            f"等待分片 1/{bucket.total}",
            key,
            "",
            0,
            outcome=PENDING,
            frag_num=1,
            total_frag=line.total_frag,
            expected_num=2,
            arrived=1,
            channel=line.channel,
        )

    def _track_peak(self) -> None:
        self.peak_buckets = max(self.peak_buckets, len(self._buckets))
        self.peak_parts = max(self.peak_parts, self._pending_parts())

    def _reject(self, base: dict, reason: str, expected: int, arrived: int) -> ReassemblyReport:
        self.rejected_total += 1
        return ReassemblyReport(
            False,
            reason,
            base["seq_key"],
            "",
            0,
            outcome=REJECT,
            frag_num=base["frag_num"],
            total_frag=base["total_frag"],
            expected_num=expected,
            arrived=arrived,
            channel=base["channel"],
        )

    def _quarantine_line(
        self,
        base: dict,
        bucket: FragmentBucket,
        reason: str,
        gap_at: int,
        expected: int,
        offending: VdmLine,
    ) -> ReassemblyReport:
        """跳号断片剥入草稿廊：留证计数，绝不计入齐套。"""
        self.rejected_total += 1
        seen = sorted(bucket.parts) + [offending.frag_num]
        lines = [bucket.parts[idx].raw for idx in sorted(bucket.parts)] + [offending.raw]
        stream = QuarantineStream(
            seq_key=base["seq_key"],
            channel=base["channel"],
            total=base["total_frag"],
            first_frag=seen[0],
            gap_at=gap_at,
            expected=expected,
            arrived=len(seen),
            parts_seen=len(seen),
            reason=reason,
            lines=lines[-16:],
        )
        self._remember_quarantine(stream)
        evidence = {
            "seq_key": stream.seq_key,
            "channel": stream.channel,
            "total_frag": stream.total,
            "expected": expected,
            "gap_at": gap_at,
            "arrived": stream.arrived,
            "parts_seen": stream.parts_seen,
            "reason": reason,
            "complete": False,
            "draft_only": True,
        }
        return ReassemblyReport(
            False,
            f"{reason}：期望分片 {expected}，收到 {gap_at}，剥入跳号草稿廊",
            base["seq_key"],
            "",
            0,
            outcome=QUARANTINE,
            frag_num=base["frag_num"],
            total_frag=base["total_frag"],
            expected_num=expected,
            arrived=stream.arrived,
            channel=base["channel"],
            evidence=evidence,
        )

    def parts_seen(self, seq_key: str) -> list[int]:
        bucket = self._buckets.get(seq_key)
        return sorted(bucket.parts) if bucket else []

    def drop_stream(self, seq_key: str) -> None:
        """整条流作废（甲口径连坐或乙口径跳号落证后），共享在途桶一并清除。"""
        self._buckets.pop(seq_key, None)

    # -- 对外：观测 -----------------------------------------------------
    def pending_keys(self) -> list[str]:
        return list(self._buckets.keys())

    def pending_summary(self) -> list[dict]:
        return [
            {
                "seq_key": key,
                "total_frag": bucket.total,
                "arrived": len(bucket.parts),
                "next_expected": bucket.next_expected(),
                "channel": bucket.channel,
            }
            for key, bucket in sorted(self._buckets.items())
        ]

    def quarantine_streams(self) -> list[dict]:
        rows = [stream.to_dict() for stream in self._quarantine.values()]
        rows.sort(key=lambda r: r["updated_at"], reverse=True)
        return rows

    def has_quarantine(self) -> bool:
        return bool(self._quarantine)

    def buffer_stats(self) -> dict:
        return {
            "pending_buckets": len(self._buckets),
            "pending_parts": self._pending_parts(),
            "peak_buckets": self.peak_buckets,
            "peak_parts": self.peak_parts,
            "max_buckets": self._max_buckets,
            "max_parts": self._max_parts,
            "evicted_buckets": self.evicted_buckets,
            "quarantine_streams": len(self._quarantine),
            "rejected_total": self.rejected_total,
            "quarantined_total": self.quarantined_total,
        }
