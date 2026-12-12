"""按比特场登记表发现切口（与文件名扫描无关）。"""
from __future__ import annotations

from importlib import import_module

BIT_FIELD_FAULT_TABLE: dict[int, str] = {
    0x5201: "sixbit_armor_gap",
    0x5202: "vdm_frag_skip",
    0x5203: "mmsi_trunc",
    0x5204: "msg_type_reuse",
    0x5205: "cog_over_unit",
    0x5206: "sog_negative",
    0x5207: "slot_overlap",
    0x5208: "channel_hop",
    0x5209: "crc_nmea_lie",
    0x520A: "asm_len_odd",
    0x520B: "draft_depth_flip",
    0x520C: "utc_rollover",
    0x520D: "dual_vdm_merge",
    0x520E: "plot_green_over",
    0x520F: "track_mix_draft",
}


def discover_faults() -> list[dict]:
    rows: list[dict] = []
    for reg_id, slug in sorted(BIT_FIELD_FAULT_TABLE.items()):
        module = import_module(f"aisframe.bitregistry.faults.{slug}")
        rows.append(
            {
                "cut_id": int(module.CUT_ID),
                "field_reg_id": int(module.FIELD_REG_ID),
                "slug": str(module.SLUG),
                "title": str(module.TITLE),
                "symptom": str(module.SYMPTOM),
                "h3_axis": str(module.H3_AXIS),
                "wired": bool(module.wired()),
            }
        )
    rows.sort(key=lambda item: item["cut_id"])
    return rows