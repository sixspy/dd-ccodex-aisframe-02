"""NMEA 0183 校验和。"""
from __future__ import annotations

import re

_CHECKSUM_TAIL = re.compile(r"\*([0-9A-Fa-f]{2})\s*$")


def checksum_body(sentence: str) -> str:
    """计算尾部 * 前字节的 XOR，返回两位大写十六进制。"""
    stripped = sentence.strip()
    match = _CHECKSUM_TAIL.search(stripped)
    if not match:
        raise ValueError("缺少星号界")
    end = match.start()
    if stripped.startswith("!") or stripped.startswith("$"):
        payload = stripped[1:end]
    else:
        raise ValueError("缺少叹号或美元符起首")
    acc = 0
    for ch in payload:
        acc ^= ord(ch)
    return f"{acc:02X}"


def verify_sentence(sentence: str, strict: bool = True) -> tuple[bool, str]:
    stripped = sentence.strip()
    match = _CHECKSUM_TAIL.search(stripped)
    if not match:
        return (not strict, "无校验域")
    declared = match.group(1).upper()
    head = stripped[: match.start()]
    try:
        actual = checksum_body(stripped)
    except ValueError as exc:
        return False, str(exc)
    ok = declared == actual
    if ok:
        return True, "校验一致"
    if strict:
        return False, f"校验不一致 声明={declared} 计算={actual}"
    return True, f"弱通过 声明={declared} 计算={actual}"