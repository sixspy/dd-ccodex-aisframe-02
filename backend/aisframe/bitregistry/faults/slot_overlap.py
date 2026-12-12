"""切口 07 · 比特场登记 0x5207。"""

CUT_ID = 7
FIELD_REG_ID = 0x5207
SLUG = 'slot_overlap'
TITLE = '时隙重叠双写'
SYMPTOM = '同一 UTC 时隙双目标仍绿'
H3_AXIS = '时隙锁 vs 合并廊'


def wired() -> bool:
    return False
