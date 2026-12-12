"""VDM 行解析。"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class VdmLine:
    talker: str
    total_frag: int
    frag_num: int
    seq_id: str
    channel: str
    payload: str
    fill_bits: int
    raw: str


def parse_vdm_line(line: str) -> VdmLine | None:
    stripped = line.strip()
    if not stripped:
        return None
    if not stripped.startswith("!"):
        return None
    try:
        star = stripped.rindex("*")
        body = stripped[1:star]
        parts = body.split(",")
        if len(parts) < 7:
            return None
        talker = parts[0]
        if not talker.endswith("VDM") and not talker.endswith("VDO"):
            return None
        total_frag = int(parts[1])
        frag_num = int(parts[2])
        seq_id = parts[3]
        channel = parts[4]
        payload = parts[5]
        tail_field = parts[6]
        if "*" in tail_field:
            fill_bits = int(tail_field.split("*", 1)[0] or "0")
        else:
            fill_bits = int(tail_field) if tail_field else 0
        return VdmLine(
            talker=talker,
            total_frag=total_frag,
            frag_num=frag_num,
            seq_id=seq_id,
            channel=channel,
            payload=payload,
            fill_bits=fill_bits,
            raw=stripped,
        )
    except (ValueError, IndexError):
        return None