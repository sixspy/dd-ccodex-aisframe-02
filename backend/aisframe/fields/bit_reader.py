"""比特场读取器。"""
from __future__ import annotations


class BitReader:
    def __init__(self, data: bytes) -> None:
        self._bytes = data
        self._bitpos = 0

    @property
    def bitpos(self) -> int:
        return self._bitpos

    def read_unsigned(self, width: int) -> int:
        if width <= 0:
            raise ValueError("宽度须为正")
        value = 0
        for _ in range(width):
            value = (value << 1) | self._read_bit()
        return value

    def read_signed(self, width: int) -> int:
        raw = self.read_unsigned(width)
        sign = 1 << (width - 1)
        if raw & sign:
            raw = raw - (1 << width)
        return raw

    def _read_bit(self) -> int:
        if self._bitpos >= len(self._bytes) * 8:
            raise IndexError("比特流耗尽")
        byte_index = self._bitpos // 8
        bit_index = 7 - (self._bitpos % 8)
        self._bitpos += 1
        return (self._bytes[byte_index] >> bit_index) & 1