"""AIS 比特场登记大表（按消息类型与槽位展开）。"""
from __future__ import annotations

FIELD_ROWS: list[dict] = []

FIELD_ROWS.append({
    "field_key": "mt1_s00",
    "message_type": 1,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "A类位置报告·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 A类位置报告 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s01",
    "message_type": 1,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "A类位置报告·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 A类位置报告 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s02",
    "message_type": 1,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "A类位置报告·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 A类位置报告 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s03",
    "message_type": 1,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "A类位置报告·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 A类位置报告 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s04",
    "message_type": 1,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "A类位置报告·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 A类位置报告 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s05",
    "message_type": 1,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "A类位置报告·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 A类位置报告 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s06",
    "message_type": 1,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "A类位置报告·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 A类位置报告 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s07",
    "message_type": 1,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "A类位置报告·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 A类位置报告 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s08",
    "message_type": 1,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "A类位置报告·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 A类位置报告 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s09",
    "message_type": 1,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "A类位置报告·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 A类位置报告 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s10",
    "message_type": 1,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "A类位置报告·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 A类位置报告 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s11",
    "message_type": 1,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "A类位置报告·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 A类位置报告 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s12",
    "message_type": 1,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "A类位置报告·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 A类位置报告 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s13",
    "message_type": 1,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "A类位置报告·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 A类位置报告 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s14",
    "message_type": 1,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "A类位置报告·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 A类位置报告 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s15",
    "message_type": 1,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "A类位置报告·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 A类位置报告 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s16",
    "message_type": 1,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "A类位置报告·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 A类位置报告 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s17",
    "message_type": 1,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "A类位置报告·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 A类位置报告 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s18",
    "message_type": 1,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "A类位置报告·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 A类位置报告 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s19",
    "message_type": 1,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "A类位置报告·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 A类位置报告 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s20",
    "message_type": 1,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "A类位置报告·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 A类位置报告 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s21",
    "message_type": 1,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "A类位置报告·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 A类位置报告 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s22",
    "message_type": 1,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "A类位置报告·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 A类位置报告 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt1_s23",
    "message_type": 1,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x520a,
    "label_cn": "A类位置报告·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 A类位置报告 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s00",
    "message_type": 2,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "A类位置报告(分配)·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 A类位置报告(分配) 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s01",
    "message_type": 2,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "A类位置报告(分配)·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 A类位置报告(分配) 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s02",
    "message_type": 2,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "A类位置报告(分配)·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 A类位置报告(分配) 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s03",
    "message_type": 2,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "A类位置报告(分配)·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 A类位置报告(分配) 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s04",
    "message_type": 2,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "A类位置报告(分配)·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 A类位置报告(分配) 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s05",
    "message_type": 2,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "A类位置报告(分配)·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 A类位置报告(分配) 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s06",
    "message_type": 2,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "A类位置报告(分配)·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 A类位置报告(分配) 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s07",
    "message_type": 2,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "A类位置报告(分配)·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 A类位置报告(分配) 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s08",
    "message_type": 2,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "A类位置报告(分配)·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 A类位置报告(分配) 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s09",
    "message_type": 2,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "A类位置报告(分配)·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 A类位置报告(分配) 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s10",
    "message_type": 2,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "A类位置报告(分配)·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 A类位置报告(分配) 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s11",
    "message_type": 2,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "A类位置报告(分配)·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 A类位置报告(分配) 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s12",
    "message_type": 2,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "A类位置报告(分配)·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 A类位置报告(分配) 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s13",
    "message_type": 2,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "A类位置报告(分配)·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 A类位置报告(分配) 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s14",
    "message_type": 2,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "A类位置报告(分配)·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 A类位置报告(分配) 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s15",
    "message_type": 2,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "A类位置报告(分配)·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 A类位置报告(分配) 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s16",
    "message_type": 2,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "A类位置报告(分配)·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 A类位置报告(分配) 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s17",
    "message_type": 2,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "A类位置报告(分配)·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 A类位置报告(分配) 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s18",
    "message_type": 2,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "A类位置报告(分配)·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 A类位置报告(分配) 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s19",
    "message_type": 2,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "A类位置报告(分配)·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 A类位置报告(分配) 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s20",
    "message_type": 2,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "A类位置报告(分配)·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 A类位置报告(分配) 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s21",
    "message_type": 2,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "A类位置报告(分配)·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 A类位置报告(分配) 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s22",
    "message_type": 2,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "A类位置报告(分配)·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 A类位置报告(分配) 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt2_s23",
    "message_type": 2,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x5204,
    "label_cn": "A类位置报告(分配)·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 A类位置报告(分配) 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s00",
    "message_type": 3,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "A类位置报告(轮询)·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 A类位置报告(轮询) 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s01",
    "message_type": 3,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "A类位置报告(轮询)·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 A类位置报告(轮询) 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s02",
    "message_type": 3,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "A类位置报告(轮询)·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 A类位置报告(轮询) 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s03",
    "message_type": 3,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "A类位置报告(轮询)·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 A类位置报告(轮询) 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s04",
    "message_type": 3,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "A类位置报告(轮询)·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 A类位置报告(轮询) 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s05",
    "message_type": 3,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "A类位置报告(轮询)·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 A类位置报告(轮询) 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s06",
    "message_type": 3,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "A类位置报告(轮询)·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 A类位置报告(轮询) 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s07",
    "message_type": 3,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "A类位置报告(轮询)·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 A类位置报告(轮询) 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s08",
    "message_type": 3,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "A类位置报告(轮询)·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 A类位置报告(轮询) 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s09",
    "message_type": 3,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "A类位置报告(轮询)·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 A类位置报告(轮询) 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s10",
    "message_type": 3,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "A类位置报告(轮询)·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 A类位置报告(轮询) 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s11",
    "message_type": 3,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "A类位置报告(轮询)·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 A类位置报告(轮询) 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s12",
    "message_type": 3,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "A类位置报告(轮询)·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 A类位置报告(轮询) 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s13",
    "message_type": 3,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "A类位置报告(轮询)·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 A类位置报告(轮询) 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s14",
    "message_type": 3,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "A类位置报告(轮询)·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 A类位置报告(轮询) 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s15",
    "message_type": 3,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "A类位置报告(轮询)·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 A类位置报告(轮询) 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s16",
    "message_type": 3,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "A类位置报告(轮询)·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 A类位置报告(轮询) 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s17",
    "message_type": 3,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "A类位置报告(轮询)·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 A类位置报告(轮询) 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s18",
    "message_type": 3,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "A类位置报告(轮询)·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 A类位置报告(轮询) 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s19",
    "message_type": 3,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "A类位置报告(轮询)·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 A类位置报告(轮询) 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s20",
    "message_type": 3,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "A类位置报告(轮询)·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 A类位置报告(轮询) 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s21",
    "message_type": 3,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "A类位置报告(轮询)·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 A类位置报告(轮询) 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s22",
    "message_type": 3,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "A类位置报告(轮询)·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 A类位置报告(轮询) 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt3_s23",
    "message_type": 3,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x520d,
    "label_cn": "A类位置报告(轮询)·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 A类位置报告(轮询) 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s00",
    "message_type": 4,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "基站报告·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 基站报告 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s01",
    "message_type": 4,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "基站报告·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 基站报告 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s02",
    "message_type": 4,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "基站报告·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 基站报告 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s03",
    "message_type": 4,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "基站报告·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 基站报告 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s04",
    "message_type": 4,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "基站报告·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 基站报告 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s05",
    "message_type": 4,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "基站报告·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 基站报告 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s06",
    "message_type": 4,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "基站报告·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 基站报告 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s07",
    "message_type": 4,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "基站报告·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 基站报告 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s08",
    "message_type": 4,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "基站报告·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 基站报告 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s09",
    "message_type": 4,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "基站报告·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 基站报告 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s10",
    "message_type": 4,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "基站报告·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 基站报告 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s11",
    "message_type": 4,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "基站报告·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 基站报告 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s12",
    "message_type": 4,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "基站报告·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 基站报告 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s13",
    "message_type": 4,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "基站报告·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 基站报告 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s14",
    "message_type": 4,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "基站报告·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 基站报告 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s15",
    "message_type": 4,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "基站报告·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 基站报告 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s16",
    "message_type": 4,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "基站报告·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 基站报告 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s17",
    "message_type": 4,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "基站报告·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 基站报告 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s18",
    "message_type": 4,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "基站报告·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 基站报告 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s19",
    "message_type": 4,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "基站报告·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 基站报告 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s20",
    "message_type": 4,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "基站报告·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 基站报告 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s21",
    "message_type": 4,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "基站报告·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 基站报告 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s22",
    "message_type": 4,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "基站报告·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 基站报告 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt4_s23",
    "message_type": 4,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x5207,
    "label_cn": "基站报告·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 基站报告 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s00",
    "message_type": 5,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "静态与航行相关·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 静态与航行相关 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s01",
    "message_type": 5,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "静态与航行相关·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 静态与航行相关 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s02",
    "message_type": 5,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "静态与航行相关·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 静态与航行相关 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s03",
    "message_type": 5,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "静态与航行相关·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 静态与航行相关 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s04",
    "message_type": 5,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "静态与航行相关·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 静态与航行相关 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s05",
    "message_type": 5,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "静态与航行相关·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 静态与航行相关 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s06",
    "message_type": 5,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "静态与航行相关·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 静态与航行相关 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s07",
    "message_type": 5,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "静态与航行相关·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 静态与航行相关 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s08",
    "message_type": 5,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "静态与航行相关·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 静态与航行相关 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s09",
    "message_type": 5,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "静态与航行相关·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 静态与航行相关 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s10",
    "message_type": 5,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "静态与航行相关·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 静态与航行相关 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s11",
    "message_type": 5,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "静态与航行相关·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 静态与航行相关 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s12",
    "message_type": 5,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "静态与航行相关·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 静态与航行相关 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s13",
    "message_type": 5,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "静态与航行相关·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 静态与航行相关 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s14",
    "message_type": 5,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "静态与航行相关·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 静态与航行相关 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s15",
    "message_type": 5,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "静态与航行相关·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 静态与航行相关 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s16",
    "message_type": 5,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "静态与航行相关·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 静态与航行相关 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s17",
    "message_type": 5,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "静态与航行相关·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 静态与航行相关 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s18",
    "message_type": 5,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "静态与航行相关·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 静态与航行相关 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s19",
    "message_type": 5,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "静态与航行相关·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 静态与航行相关 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s20",
    "message_type": 5,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "静态与航行相关·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 静态与航行相关 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s21",
    "message_type": 5,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "静态与航行相关·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 静态与航行相关 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s22",
    "message_type": 5,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "静态与航行相关·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 静态与航行相关 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt5_s23",
    "message_type": 5,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x5201,
    "label_cn": "静态与航行相关·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 静态与航行相关 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s00",
    "message_type": 18,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "B类位置报告·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 B类位置报告 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s01",
    "message_type": 18,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "B类位置报告·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 B类位置报告 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s02",
    "message_type": 18,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "B类位置报告·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 B类位置报告 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s03",
    "message_type": 18,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "B类位置报告·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 B类位置报告 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s04",
    "message_type": 18,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "B类位置报告·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 B类位置报告 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s05",
    "message_type": 18,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "B类位置报告·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 B类位置报告 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s06",
    "message_type": 18,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "B类位置报告·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 B类位置报告 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s07",
    "message_type": 18,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "B类位置报告·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 B类位置报告 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s08",
    "message_type": 18,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "B类位置报告·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 B类位置报告 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s09",
    "message_type": 18,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "B类位置报告·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 B类位置报告 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s10",
    "message_type": 18,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "B类位置报告·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 B类位置报告 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s11",
    "message_type": 18,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "B类位置报告·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 B类位置报告 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s12",
    "message_type": 18,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "B类位置报告·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 B类位置报告 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s13",
    "message_type": 18,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "B类位置报告·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 B类位置报告 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s14",
    "message_type": 18,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "B类位置报告·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 B类位置报告 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s15",
    "message_type": 18,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "B类位置报告·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 B类位置报告 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s16",
    "message_type": 18,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "B类位置报告·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 B类位置报告 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s17",
    "message_type": 18,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "B类位置报告·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 B类位置报告 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s18",
    "message_type": 18,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "B类位置报告·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 B类位置报告 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s19",
    "message_type": 18,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "B类位置报告·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 B类位置报告 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s20",
    "message_type": 18,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "B类位置报告·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 B类位置报告 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s21",
    "message_type": 18,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "B类位置报告·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 B类位置报告 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s22",
    "message_type": 18,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "B类位置报告·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 B类位置报告 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt18_s23",
    "message_type": 18,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x520a,
    "label_cn": "B类位置报告·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 B类位置报告 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s00",
    "message_type": 19,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "B类扩展位置·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 B类扩展位置 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s01",
    "message_type": 19,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "B类扩展位置·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 B类扩展位置 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s02",
    "message_type": 19,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "B类扩展位置·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 B类扩展位置 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s03",
    "message_type": 19,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "B类扩展位置·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 B类扩展位置 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s04",
    "message_type": 19,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "B类扩展位置·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 B类扩展位置 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s05",
    "message_type": 19,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "B类扩展位置·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 B类扩展位置 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s06",
    "message_type": 19,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "B类扩展位置·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 B类扩展位置 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s07",
    "message_type": 19,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "B类扩展位置·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 B类扩展位置 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s08",
    "message_type": 19,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "B类扩展位置·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 B类扩展位置 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s09",
    "message_type": 19,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "B类扩展位置·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 B类扩展位置 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s10",
    "message_type": 19,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "B类扩展位置·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 B类扩展位置 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s11",
    "message_type": 19,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "B类扩展位置·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 B类扩展位置 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s12",
    "message_type": 19,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "B类扩展位置·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 B类扩展位置 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s13",
    "message_type": 19,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "B类扩展位置·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 B类扩展位置 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s14",
    "message_type": 19,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "B类扩展位置·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 B类扩展位置 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s15",
    "message_type": 19,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "B类扩展位置·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 B类扩展位置 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s16",
    "message_type": 19,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "B类扩展位置·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 B类扩展位置 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s17",
    "message_type": 19,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "B类扩展位置·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 B类扩展位置 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s18",
    "message_type": 19,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "B类扩展位置·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 B类扩展位置 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s19",
    "message_type": 19,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "B类扩展位置·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 B类扩展位置 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s20",
    "message_type": 19,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "B类扩展位置·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 B类扩展位置 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s21",
    "message_type": 19,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "B类扩展位置·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 B类扩展位置 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s22",
    "message_type": 19,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "B类扩展位置·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 B类扩展位置 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt19_s23",
    "message_type": 19,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x5204,
    "label_cn": "B类扩展位置·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 B类扩展位置 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s00",
    "message_type": 21,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "助航设备·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 助航设备 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s01",
    "message_type": 21,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "助航设备·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 助航设备 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s02",
    "message_type": 21,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "助航设备·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 助航设备 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s03",
    "message_type": 21,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "助航设备·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 助航设备 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s04",
    "message_type": 21,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "助航设备·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 助航设备 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s05",
    "message_type": 21,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "助航设备·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 助航设备 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s06",
    "message_type": 21,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "助航设备·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 助航设备 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s07",
    "message_type": 21,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "助航设备·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 助航设备 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s08",
    "message_type": 21,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "助航设备·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 助航设备 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s09",
    "message_type": 21,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "助航设备·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 助航设备 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s10",
    "message_type": 21,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "助航设备·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 助航设备 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s11",
    "message_type": 21,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "助航设备·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 助航设备 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s12",
    "message_type": 21,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "助航设备·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 助航设备 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s13",
    "message_type": 21,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "助航设备·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 助航设备 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s14",
    "message_type": 21,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "助航设备·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 助航设备 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s15",
    "message_type": 21,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "助航设备·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 助航设备 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s16",
    "message_type": 21,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "助航设备·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 助航设备 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s17",
    "message_type": 21,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "助航设备·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 助航设备 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s18",
    "message_type": 21,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "助航设备·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 助航设备 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s19",
    "message_type": 21,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "助航设备·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 助航设备 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s20",
    "message_type": 21,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "助航设备·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 助航设备 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s21",
    "message_type": 21,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "助航设备·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 助航设备 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s22",
    "message_type": 21,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "助航设备·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 助航设备 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt21_s23",
    "message_type": 21,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x520d,
    "label_cn": "助航设备·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 助航设备 的第 138 至 146 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s00",
    "message_type": 24,
    "slot_index": 0,
    "bit_start": 0,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "静态数据(分片)·槽0",
    "unit": "节",
    "signed": True,
    "scale": 10,
    "doc": "槽位 0 承载 静态数据(分片) 的第 0 至 6 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s01",
    "message_type": 24,
    "slot_index": 1,
    "bit_start": 6,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "静态数据(分片)·槽1",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 1 承载 静态数据(分片) 的第 6 至 12 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s02",
    "message_type": 24,
    "slot_index": 2,
    "bit_start": 12,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "静态数据(分片)·槽2",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 2 承载 静态数据(分片) 的第 12 至 18 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s03",
    "message_type": 24,
    "slot_index": 3,
    "bit_start": 18,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "静态数据(分片)·槽3",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 3 承载 静态数据(分片) 的第 18 至 24 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s04",
    "message_type": 24,
    "slot_index": 4,
    "bit_start": 24,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "静态数据(分片)·槽4",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 4 承载 静态数据(分片) 的第 24 至 30 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s05",
    "message_type": 24,
    "slot_index": 5,
    "bit_start": 30,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "静态数据(分片)·槽5",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 5 承载 静态数据(分片) 的第 30 至 36 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s06",
    "message_type": 24,
    "slot_index": 6,
    "bit_start": 36,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "静态数据(分片)·槽6",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 6 承载 静态数据(分片) 的第 36 至 42 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s07",
    "message_type": 24,
    "slot_index": 7,
    "bit_start": 42,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "静态数据(分片)·槽7",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 7 承载 静态数据(分片) 的第 42 至 48 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s08",
    "message_type": 24,
    "slot_index": 8,
    "bit_start": 48,
    "bit_length": 6,
    "registry_band": 0x5207,
    "label_cn": "静态数据(分片)·槽8",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 8 承载 静态数据(分片) 的第 48 至 54 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s09",
    "message_type": 24,
    "slot_index": 9,
    "bit_start": 54,
    "bit_length": 6,
    "registry_band": 0x5208,
    "label_cn": "静态数据(分片)·槽9",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 9 承载 静态数据(分片) 的第 54 至 60 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s10",
    "message_type": 24,
    "slot_index": 10,
    "bit_start": 60,
    "bit_length": 6,
    "registry_band": 0x5209,
    "label_cn": "静态数据(分片)·槽10",
    "unit": "无量纲",
    "signed": True,
    "scale": 1,
    "doc": "槽位 10 承载 静态数据(分片) 的第 60 至 66 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s11",
    "message_type": 24,
    "slot_index": 11,
    "bit_start": 66,
    "bit_length": 6,
    "registry_band": 0x520a,
    "label_cn": "静态数据(分片)·槽11",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 11 承载 静态数据(分片) 的第 66 至 72 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s12",
    "message_type": 24,
    "slot_index": 12,
    "bit_start": 72,
    "bit_length": 6,
    "registry_band": 0x520b,
    "label_cn": "静态数据(分片)·槽12",
    "unit": "节",
    "signed": False,
    "scale": 10,
    "doc": "槽位 12 承载 静态数据(分片) 的第 72 至 78 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s13",
    "message_type": 24,
    "slot_index": 13,
    "bit_start": 78,
    "bit_length": 6,
    "registry_band": 0x520c,
    "label_cn": "静态数据(分片)·槽13",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 13 承载 静态数据(分片) 的第 78 至 84 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s14",
    "message_type": 24,
    "slot_index": 14,
    "bit_start": 84,
    "bit_length": 6,
    "registry_band": 0x520d,
    "label_cn": "静态数据(分片)·槽14",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 14 承载 静态数据(分片) 的第 84 至 90 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s15",
    "message_type": 24,
    "slot_index": 15,
    "bit_start": 90,
    "bit_length": 6,
    "registry_band": 0x520e,
    "label_cn": "静态数据(分片)·槽15",
    "unit": "无量纲",
    "signed": True,
    "scale": 10,
    "doc": "槽位 15 承载 静态数据(分片) 的第 90 至 96 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s16",
    "message_type": 24,
    "slot_index": 16,
    "bit_start": 96,
    "bit_length": 6,
    "registry_band": 0x520f,
    "label_cn": "静态数据(分片)·槽16",
    "unit": "节",
    "signed": False,
    "scale": 1,
    "doc": "槽位 16 承载 静态数据(分片) 的第 96 至 102 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s17",
    "message_type": 24,
    "slot_index": 17,
    "bit_start": 102,
    "bit_length": 6,
    "registry_band": 0x5201,
    "label_cn": "静态数据(分片)·槽17",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 17 承载 静态数据(分片) 的第 102 至 108 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s18",
    "message_type": 24,
    "slot_index": 18,
    "bit_start": 108,
    "bit_length": 6,
    "registry_band": 0x5202,
    "label_cn": "静态数据(分片)·槽18",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 18 承载 静态数据(分片) 的第 108 至 114 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s19",
    "message_type": 24,
    "slot_index": 19,
    "bit_start": 114,
    "bit_length": 6,
    "registry_band": 0x5203,
    "label_cn": "静态数据(分片)·槽19",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 19 承载 静态数据(分片) 的第 114 至 120 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s20",
    "message_type": 24,
    "slot_index": 20,
    "bit_start": 120,
    "bit_length": 6,
    "registry_band": 0x5204,
    "label_cn": "静态数据(分片)·槽20",
    "unit": "节",
    "signed": True,
    "scale": 1,
    "doc": "槽位 20 承载 静态数据(分片) 的第 120 至 126 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s21",
    "message_type": 24,
    "slot_index": 21,
    "bit_start": 126,
    "bit_length": 6,
    "registry_band": 0x5205,
    "label_cn": "静态数据(分片)·槽21",
    "unit": "无量纲",
    "signed": False,
    "scale": 10,
    "doc": "槽位 21 承载 静态数据(分片) 的第 126 至 132 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s22",
    "message_type": 24,
    "slot_index": 22,
    "bit_start": 132,
    "bit_length": 6,
    "registry_band": 0x5206,
    "label_cn": "静态数据(分片)·槽22",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 22 承载 静态数据(分片) 的第 132 至 138 比特",
})

FIELD_ROWS.append({
    "field_key": "mt24_s23",
    "message_type": 24,
    "slot_index": 23,
    "bit_start": 138,
    "bit_length": 8,
    "registry_band": 0x5207,
    "label_cn": "静态数据(分片)·槽23",
    "unit": "无量纲",
    "signed": False,
    "scale": 1,
    "doc": "槽位 23 承载 静态数据(分片) 的第 138 至 146 比特",
})

def lookup(field_key: str) -> dict | None:
    for row in FIELD_ROWS:
        if row["field_key"] == field_key:
            return row
    return None


def by_message_type(message_type: int) -> list[dict]:
    return [row for row in FIELD_ROWS if int(row["message_type"]) == int(message_type)]


def registry_stats() -> dict:
    bands = {row["registry_band"] for row in FIELD_ROWS}
    return {
        "row_count": len(FIELD_ROWS),
        "message_types": sorted({row["message_type"] for row in FIELD_ROWS}),
        "registry_bands": sorted(bands),
    }


def export_flat(limit: int | None = None) -> list[dict]:
    rows = list(FIELD_ROWS)
    if limit is not None:
        rows = rows[: int(limit)]
    return rows
