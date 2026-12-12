"""装甲管线：校验 + 六比特还原。"""
from __future__ import annotations

from dataclasses import dataclass

from aisframe.armoring.nmea_crc import verify_sentence
from aisframe.armoring.six_bit import decode_payload, padding_status


@dataclass
class ArmorOutcome:
    ok: bool
    message: str
    payload: bytes
    fill_report: dict | None


def armor_pipeline(sentence: str, payload_armored: str, strict_crc: bool = True) -> ArmorOutcome:
    ok_crc, crc_msg = verify_sentence(sentence, strict=strict_crc)
    if not ok_crc:
        return ArmorOutcome(False, crc_msg, b"", None)
    try:
        raw = decode_payload(payload_armored)
    except ValueError as exc:
        return ArmorOutcome(False, f"装甲失败: {exc}", b"", None)
    fill = padding_status(payload_armored, expected_fill_bits=0)
    return ArmorOutcome(True, crc_msg, raw, fill)