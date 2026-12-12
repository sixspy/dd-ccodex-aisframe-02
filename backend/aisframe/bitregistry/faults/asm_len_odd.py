"""切口 10 · 比特场登记 0x520a。"""

CUT_ID = 10
FIELD_REG_ID = 0x520a
SLUG = 'asm_len_odd'
TITLE = '装配长度奇偶错'
SYMPTOM = '装配比特总长奇偶与登记不符'
H3_AXIS = '拒装配 vs 奇偶廊'


def wired() -> bool:
    return False
