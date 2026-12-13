"""航迹草稿与正式册。"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TrackPoint:
    mmsi: int
    latitude: float | None
    longitude: float | None
    sog_knots: float | None
    cog_deg: float | None
    layer: str
    utc_label: str
    source_seq: str = ""


@dataclass
class TrackBook:
    draft: dict[int, list[TrackPoint]] = field(default_factory=dict)
    formal: dict[int, list[TrackPoint]] = field(default_factory=dict)

    def sealed(self, mmsi: int, seq_key: str) -> bool:
        """该流是否已升过正式册（幂等护栏，防双路重复升册）。"""
        return any(p.source_seq == seq_key for p in self.formal.get(mmsi, []))

    def append_draft(self, point: TrackPoint) -> None:
        self.draft.setdefault(point.mmsi, []).append(point)

    def promote(self, mmsi: int, allow_mix: bool = False) -> tuple[bool, str]:
        rows = self.draft.get(mmsi, [])
        if not rows:
            return False, "无草稿可升"
        formal_rows = self.formal.setdefault(mmsi, [])
        if formal_rows and not allow_mix:
            return False, "正式册非空禁止混升"
        formal_rows.extend(rows)
        self.draft[mmsi] = []
        return True, f"晋升 {len(rows)} 点"

    def plot_candidates(self) -> list[dict]:
        out: list[dict] = []
        for layer, book in (("formal", self.formal), ("draft", self.draft)):
            for mmsi, points in book.items():
                if not points:
                    continue
                last = points[-1]
                out.append(
                    {
                        "mmsi": mmsi,
                        "layer": layer,
                        "latitude": last.latitude,
                        "longitude": last.longitude,
                        "sog_knots": last.sog_knots,
                        "cog_deg": last.cog_deg,
                        "utc_label": last.utc_label,
                    }
                )
        return out