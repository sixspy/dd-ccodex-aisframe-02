"""切口 04 · 比特场登记 0x5204。"""

CUT_ID = 4
FIELD_REG_ID = 0x5204
SLUG = 'msg_type_reuse'
TITLE = '未登记消息类型'
SYMPTOM = '消息类型未入登记表仍路由'
H3_AXIS = '零增正式 vs 未登记廊'


def wired() -> bool:
    return False
