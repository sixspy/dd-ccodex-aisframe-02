"""切口 09 · 比特场登记 0x5209。"""

CUT_ID = 9
FIELD_REG_ID = 0x5209
SLUG = 'crc_nmea_lie'
TITLE = 'NMEA 校验撒谎'
SYMPTOM = '校验和不匹配仍通过'
H3_AXIS = '硬拒 vs 弱校验廊'


def wired() -> bool:
    return False
