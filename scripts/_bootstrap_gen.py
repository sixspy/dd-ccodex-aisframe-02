"""一次性生成故障空桩与比特场大表（母仓搭建用）。"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FAULTS = [
    (1, 0x5201, "sixbit_armor_gap", "装甲填充缺失", "六比特装甲缺填充仍解包", "拒帧 vs 装甲草稿廊"),
    (2, 0x5202, "vdm_frag_skip", "分片序号跳变", "VDM 分片序号跳号仍拼装", "拒拼 vs 跳号草稿"),
    (3, 0x5203, "mmsi_trunc", "MMSI 比特截断", "海上移动业务标识被截断仍升册", "拒册 vs 截断草稿"),
    (4, 0x5204, "msg_type_reuse", "未登记消息类型", "消息类型未入登记表仍路由", "零增正式 vs 未登记廊"),
    (5, 0x5205, "cog_over_unit", "航向超量程仍绘图", "对地航向超 360 仍画雷达点", "拒绘 vs 量程外点"),
    (6, 0x5206, "sog_negative", "速度字段下溢", "对地航速下溢仍当有效", "拒速 vs 下溢草稿"),
    (7, 0x5207, "slot_overlap", "时隙重叠双写", "同一 UTC 时隙双目标仍绿", "时隙锁 vs 合并廊"),
    (8, 0x5208, "channel_hop", "信道字节中途变", "装配电文信道字段中途跳变", "拒帧 vs 分信道草稿"),
    (9, 0x5209, "crc_nmea_lie", "NMEA 校验撒谎", "校验和不匹配仍通过", "硬拒 vs 弱校验廊"),
    (10, 0x520A, "asm_len_odd", "装配长度奇偶错", "装配比特总长奇偶与登记不符", "拒装配 vs 奇偶廊"),
    (11, 0x520B, "draft_depth_flip", "吃水符号翻转", "静吃水符号翻转仍入库", "拒深 vs 符号廊"),
    (12, 0x520C, "utc_rollover", "UTC 秒回绕", "秒字段回绕仍当时序新帧", "单调秒 vs 回绕挂起"),
    (13, 0x520D, "dual_vdm_merge", "双 VDM 合并假完成", "两条多片流交叉仍标完成", "单流完成 vs 交叉草稿"),
    (14, 0x520E, "plot_green_over", "雷达点超限仍绿", "绘图队列超限仍显示全绿", "硬拒绘 vs 超限廊"),
    (15, 0x520F, "track_mix_draft", "航迹草稿升正式", "草稿航迹与正式混读升册", "禁混读 vs 标签升正"),
]

MSG_TYPES = {
    1: "A类位置报告",
    2: "A类位置报告(分配)",
    3: "A类位置报告(轮询)",
    4: "基站报告",
    5: "静态与航行相关",
    18: "B类位置报告",
    19: "B类扩展位置",
    21: "助航设备",
    24: "静态数据(分片)",
}


def write_faults() -> None:
    base = ROOT / "backend/aisframe/bitregistry/faults"
    base.mkdir(parents=True, exist_ok=True)
    for cut, reg, slug, title, symptom, h3 in FAULTS:
        text = f'''"""切口 {cut:02d} · 比特场登记 {reg:#06x}。"""

CUT_ID = {cut}
FIELD_REG_ID = {reg:#06x}
SLUG = {slug!r}
TITLE = {title!r}
SYMPTOM = {symptom!r}
H3_AXIS = {h3!r}


def wired() -> bool:
    return False
'''
        (base / f"{slug}.py").write_text(text, encoding="utf-8")


def write_lexicon() -> None:
    path = ROOT / "backend/aisframe/fields/field_registry_lexicon.py"
    chunks: list[str] = [
        '"""AIS 比特场登记大表（按消息类型与槽位展开）。"""',
        "from __future__ import annotations",
        "",
        "FIELD_ROWS: list[dict] = []",
        "",
    ]
    idx = 0
    for mt, label in MSG_TYPES.items():
        for slot in range(24):
            idx += 1
            bit_start = slot * 6
            bit_len = 6 if slot < 23 else 8
            field_key = f"mt{mt}_s{slot:02d}"
            unit = "无量纲" if slot % 4 else "节"
            signed = slot % 5 == 0
            scale = 1 if slot % 3 else 10
            band = 0x5200 + (idx % 15) + 1
            chunks.extend(
                [
                    "FIELD_ROWS.append({",
                    f'    "field_key": "{field_key}",',
                    f'    "message_type": {mt},',
                    f'    "slot_index": {slot},',
                    f'    "bit_start": {bit_start},',
                    f'    "bit_length": {bit_len},',
                    f'    "registry_band": {band:#06x},',
                    f'    "label_cn": "{label}·槽{slot}",',
                    f'    "unit": "{unit}",',
                    f'    "signed": {signed},',
                    f'    "scale": {scale},',
                    f'    "doc": "槽位 {slot} 承载 {label} 的第 {bit_start} 至 {bit_start + bit_len} 比特",',
                    "})",
                    "",
                ]
            )
    chunks.extend(
        [
            "def lookup(field_key: str) -> dict | None:",
            '    for row in FIELD_ROWS:',
            '        if row["field_key"] == field_key:',
            "            return row",
            "    return None",
            "",
            "",
            "def by_message_type(message_type: int) -> list[dict]:",
            '    return [row for row in FIELD_ROWS if int(row["message_type"]) == int(message_type)]',
            "",
            "",
            "def registry_stats() -> dict:",
            '    bands = {row["registry_band"] for row in FIELD_ROWS}',
            "    return {",
            '        "row_count": len(FIELD_ROWS),',
            '        "message_types": sorted({row["message_type"] for row in FIELD_ROWS}),',
            '        "registry_bands": sorted(bands),',
            "    }",
            "",
            "",
            "def export_flat(limit: int | None = None) -> list[dict]:",
            "    rows = list(FIELD_ROWS)",
            "    if limit is not None:",
            "        rows = rows[: int(limit)]",
            "    return rows",
            "",
        ]
    )
    path.write_text("\n".join(chunks), encoding="utf-8")


def main() -> None:
    write_faults()
    write_lexicon()
    print("ok")


if __name__ == "__main__":
    main()