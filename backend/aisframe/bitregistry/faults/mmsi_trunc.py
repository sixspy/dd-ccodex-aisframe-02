"""切口 03 · 比特场登记 0x5203。"""

CUT_ID = 3
FIELD_REG_ID = 0x5203
SLUG = 'mmsi_trunc'
TITLE = 'MMSI 比特截断'
SYMPTOM = '海上移动业务标识被截断仍升册'
H3_AXIS = '拒册 vs 截断草稿'


def wired() -> bool:
    return False
