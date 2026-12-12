"""摄入前校验。"""
from __future__ import annotations

MAX_LINES = 5000
MAX_LINE_LEN = 256


def validate_source_name(name: str) -> tuple[bool, str]:
    trimmed = name.strip()
    if not trimmed:
        return False, "来源名不能为空"
    if len(trimmed) > 64:
        return False, "来源名过长"
    return True, trimmed


def validate_text_bulk(text: str) -> tuple[bool, str]:
    if not text.strip():
        return False, "空文本"
    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        return False, f"行数超过 {MAX_LINES}"
    for line in lines:
        if len(line) > MAX_LINE_LEN:
            return False, "单行过长"
    return True, "通过"