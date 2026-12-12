"""切口 05 · 比特场登记 0x5205。"""

CUT_ID = 5
FIELD_REG_ID = 0x5205
SLUG = 'cog_over_unit'
TITLE = '航向超量程仍绘图'
SYMPTOM = '对地航向超 360 仍画雷达点'
H3_AXIS = '拒绘 vs 量程外点'


def wired() -> bool:
    return False
