"""UTC 时隙册。"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SlotKey:
    epoch_second: int
    channel: str

    def key(self) -> str:
        return f"{self.epoch_second}:{self.channel}"


@dataclass
class SlotRecord:
    slot_key: str
    mmsi: int
    message_type: int
    status: str


class SlotLedger:
    def __init__(self) -> None:
        self._rows: dict[str, SlotRecord] = {}

    def claim(self, epoch_second: int, channel: str, mmsi: int, message_type: int) -> tuple[bool, str]:
        sk = SlotKey(epoch_second, channel).key()
        existing = self._rows.get(sk)
        if existing and existing.mmsi != mmsi:
            return False, "时隙重叠"
        self._rows[sk] = SlotRecord(sk, mmsi, message_type, "occupied")
        return True, "时隙已占"

    def get(self, epoch_second: int, channel: str) -> SlotRecord | None:
        return self._rows.get(SlotKey(epoch_second, channel).key())

    def list_recent(self, limit: int = 50) -> list[dict]:
        items = list(self._rows.values())
        items.sort(key=lambda r: r.slot_key, reverse=True)
        return [
            {
                "slot_key": r.slot_key,
                "mmsi": r.mmsi,
                "message_type": r.message_type,
                "status": r.status,
            }
            for r in items[:limit]
        ]