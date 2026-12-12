"""切口 12 · 比特场登记 0x520c。"""

CUT_ID = 12
FIELD_REG_ID = 0x520c
SLUG = 'utc_rollover'
TITLE = 'UTC 秒回绕'
SYMPTOM = '秒字段回绕仍当时序新帧'
H3_AXIS = '单调秒 vs 回绕挂起'


def wired() -> bool:
    return False
