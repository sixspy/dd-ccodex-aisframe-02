"""VDM 文本摄入管线。"""
from __future__ import annotations

from dataclasses import dataclass

from aisframe.armoring.pipeline import armor_pipeline
from aisframe.fields.decoder import decode_common, validate_ranges
from aisframe.store.repos import IngestRepo, MessageRepo, SlotRepo, TrackRepo
from aisframe.store.sqlite_store import SqliteStore
from aisframe.timeline.slots import SlotLedger
from aisframe.timeline.tracks import TrackBook, TrackPoint
from aisframe.vdm.parser import parse_vdm_line
from aisframe.vdm.reassembler import VdmReassembler


@dataclass
class IngestOutcome:
    job_key: str
    line_count: int
    ok_count: int
    fail_count: int
    notes: list[str]


class IngestPipeline:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store
        self.reassembler = VdmReassembler()
        self.slot_ledger = SlotLedger()
        self.track_book = TrackBook()

    def run(self, operator_id: int, source_name: str, text: str, strict_crc: bool = True) -> IngestOutcome:
        ingest_repo = IngestRepo(self.store)
        msg_repo = MessageRepo(self.store)
        slot_repo = SlotRepo(self.store)
        track_repo = TrackRepo(self.store)
        job_key = ingest_repo.create_job(operator_id, source_name)
        lines = [ln for ln in text.splitlines() if ln.strip()]
        ok_count = 0
        fail_count = 0
        notes: list[str] = []
        for raw_line in lines:
            parsed = parse_vdm_line(raw_line)
            if parsed is None:
                fail_count += 1
                notes.append(f"无法解析行: {raw_line[:40]}")
                continue
            frag_crc = armor_pipeline(raw_line, parsed.payload, strict_crc=strict_crc)
            if not frag_crc.ok:
                fail_count += 1
                notes.append(frag_crc.message)
                continue
            report = self.reassembler.ingest(parsed)
            if not report.ok:
                if report.message.startswith("等待分片"):
                    notes.append(report.message)
                    continue
                fail_count += 1
                notes.append(report.message)
                continue
            armor = armor_pipeline(raw_line, report.armored, strict_crc=False)
            if not armor.ok:
                fail_count += 1
                notes.append(armor.message)
                continue
            decoded = decode_common(armor.payload)
            issues = validate_ranges(decoded, strict=strict_crc)
            status = "ok" if not issues else "warn"
            if issues:
                notes.extend(issues)
            msg_repo.insert_message(
                job_key,
                report.seq_key,
                parsed.channel,
                decoded.get("message_type"),
                decoded.get("mmsi"),
                armor.payload,
                decoded,
                status,
            )
            epoch_second = hash(report.seq_key) % 86400
            mmsi = int(decoded.get("mmsi") or 0)
            mt = int(decoded.get("message_type") or 0)
            claimed, slot_msg = self.slot_ledger.claim(epoch_second, parsed.channel, mmsi, mt)
            slot_repo.upsert(
                f"{epoch_second}:{parsed.channel}",
                mmsi,
                mt,
                "occupied" if claimed else "overlap",
            )
            if not claimed:
                notes.append(slot_msg)
            point = TrackPoint(
                mmsi=mmsi,
                latitude=decoded.get("latitude"),
                longitude=decoded.get("longitude"),
                sog_knots=decoded.get("sog_knots"),
                cog_deg=decoded.get("cog_deg"),
                layer="draft",
                utc_label=f"slot-{epoch_second}",
            )
            self.track_book.append_draft(point)
            track_repo.insert_point(
                mmsi,
                "draft",
                point.latitude,
                point.longitude,
                point.sog_knots,
                point.cog_deg,
                point.utc_label,
            )
            ok_count += 1
        ingest_repo.finish_job(job_key, len(lines), ok_count, fail_count)
        return IngestOutcome(job_key, len(lines), ok_count, fail_count, notes[:20])