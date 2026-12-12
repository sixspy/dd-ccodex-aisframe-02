"""常见 AIS 消息比特解码。"""
from __future__ import annotations

from aisframe.fields.bit_reader import BitReader

REGISTERED_TYPES = {1, 2, 3, 4, 5, 18, 19, 21, 24}


def decode_common(payload: bytes) -> dict:
    reader = BitReader(payload)
    msg_type = reader.read_unsigned(6)
    repeat = reader.read_unsigned(2)
    mmsi = reader.read_unsigned(30)
    body: dict = {
        "message_type": msg_type,
        "repeat_indicator": repeat,
        "mmsi": mmsi,
        "registered_type": msg_type in REGISTERED_TYPES,
    }
    if msg_type in (1, 2, 3):
        body.update(_decode_class_a_position(reader))
    elif msg_type == 5:
        body.update(_decode_static_voyage(reader))
    elif msg_type in (18, 19):
        body.update(_decode_class_b_position(reader))
    elif msg_type == 4:
        body.update(_decode_base_station(reader))
    else:
        body["note"] = "未展开的消息体"
    return body


def _decode_class_a_position(reader: BitReader) -> dict:
    nav_status = reader.read_unsigned(4)
    rot = reader.read_signed(8)
    sog = reader.read_unsigned(10)
    pos_acc = reader.read_unsigned(1)
    lon = reader.read_signed(28)
    lat = reader.read_signed(27)
    cog = reader.read_unsigned(12)
    heading = reader.read_unsigned(9)
    return {
        "nav_status": nav_status,
        "rate_of_turn": rot,
        "sog_raw": sog,
        "sog_knots": sog / 10.0 if sog != 1023 else None,
        "position_accuracy": pos_acc,
        "longitude": lon / 600000.0 if lon != 0x6791AC0 else None,
        "latitude": lat / 600000.0 if lat != 0x3412140 else None,
        "cog_raw": cog,
        "cog_deg": cog / 10.0 if cog != 3600 else None,
        "true_heading": heading,
    }


def _decode_class_b_position(reader: BitReader) -> dict:
    sog = reader.read_unsigned(10)
    pos_acc = reader.read_unsigned(1)
    lon = reader.read_signed(28)
    lat = reader.read_signed(27)
    cog = reader.read_unsigned(12)
    return {
        "sog_raw": sog,
        "sog_knots": sog / 10.0 if sog != 1023 else None,
        "position_accuracy": pos_acc,
        "longitude": lon / 600000.0 if lon != 0x6791AC0 else None,
        "latitude": lat / 600000.0 if lat != 0x3412140 else None,
        "cog_raw": cog,
        "cog_deg": cog / 10.0 if cog != 3600 else None,
    }


def _decode_static_voyage(reader: BitReader) -> dict:
    ais_version = reader.read_unsigned(2)
    imo = reader.read_unsigned(30)
    call_sign = _read_text(reader, 42)
    name = _read_text(reader, 120)
    ship_type = reader.read_unsigned(8)
    dim_bow = reader.read_unsigned(9)
    dim_stern = reader.read_unsigned(9)
    dim_port = reader.read_unsigned(6)
    dim_starboard = reader.read_unsigned(6)
    epfd = reader.read_unsigned(4)
    eta_month = reader.read_unsigned(4)
    eta_day = reader.read_unsigned(5)
    eta_hour = reader.read_unsigned(5)
    eta_minute = reader.read_unsigned(6)
    draught = reader.read_unsigned(8)
    dest = _read_text(reader, 120)
    return {
        "ais_version": ais_version,
        "imo": imo,
        "call_sign": call_sign.strip("@"),
        "ship_name": name.strip("@"),
        "ship_type": ship_type,
        "dimension_bow": dim_bow,
        "dimension_stern": dim_stern,
        "dimension_port": dim_port,
        "dimension_starboard": dim_starboard,
        "epfd": epfd,
        "eta": f"{eta_month:02d}-{eta_day:02d} {eta_hour:02d}:{eta_minute:02d}",
        "draught_raw": draught,
        "draught_m": draught / 10.0 if draught != 0 else None,
        "destination": dest.strip("@"),
    }


def _decode_base_station(reader: BitReader) -> dict:
    year = reader.read_unsigned(14)
    month = reader.read_unsigned(4)
    day = reader.read_unsigned(5)
    hour = reader.read_unsigned(5)
    minute = reader.read_unsigned(6)
    second = reader.read_unsigned(6)
    fix_quality = reader.read_unsigned(4)
    lon = reader.read_signed(28)
    lat = reader.read_signed(27)
    return {
        "utc": f"{year:04d}-{month:02d}-{day:02d}T{hour:02d}:{minute:02d}:{second:02d}Z",
        "fix_quality": fix_quality,
        "longitude": lon / 600000.0,
        "latitude": lat / 600000.0,
    }


def _read_text(reader: BitReader, width: int) -> str:
    chars: list[str] = []
    for _ in range(width // 6):
        val = reader.read_unsigned(6)
        if val == 0:
            chars.append("@")
        else:
            chars.append(chr(val + 48 if val < 40 else val + 56))
    return "".join(chars)


def validate_ranges(decoded: dict, strict: bool = True) -> list[str]:
    issues: list[str] = []
    cog = decoded.get("cog_deg")
    if cog is not None and (cog < 0 or cog >= 360):
        issues.append("航向超量程")
    sog = decoded.get("sog_knots")
    if sog is not None and sog < 0:
        issues.append("航速下溢")
    if not decoded.get("registered_type", True):
        issues.append("消息类型未登记")
    mmsi = decoded.get("mmsi")
    if mmsi is not None and mmsi < 100000000:
        issues.append("MMSI 可疑截断")
    if strict:
        return issues
    return []