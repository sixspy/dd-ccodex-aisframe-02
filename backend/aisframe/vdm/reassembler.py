"""VDM 分片拼装。"""
from __future__ import annotations

from dataclasses import dataclass, field

from aisframe.vdm.parser import VdmLine


@dataclass
class FragmentBucket:
    seq_key: str
    total: int
    parts: dict[int, VdmLine] = field(default_factory=dict)
    channel: str = ""

    def add(self, line: VdmLine) -> str | None:
        if self.total != line.total_frag:
            return "分片总数不一致"
        if self.channel and self.channel != line.channel:
            return "信道中途变"
        if not self.channel:
            self.channel = line.channel
        if line.frag_num in self.parts:
            return "重复分片"
        prev = max(self.parts) if self.parts else 0
        if line.frag_num != prev + 1 and prev != 0:
            return "分片序号跳变"
        self.parts[line.frag_num] = line
        return None

    def complete(self) -> bool:
        return len(self.parts) == self.total and self.total > 0

    def merged_payload(self) -> str:
        chars: list[str] = []
        for idx in sorted(self.parts):
            chars.append(self.parts[idx].payload)
        return "".join(chars)

    def merged_fill_bits(self) -> int:
        if not self.parts:
            return 0
        return self.parts[max(self.parts)].fill_bits


@dataclass
class ReassemblyReport:
    ok: bool
    message: str
    seq_key: str
    armored: str
    fill_bits: int


class VdmReassembler:
    def __init__(self) -> None:
        self._buckets: dict[str, FragmentBucket] = {}

    def ingest(self, line: VdmLine) -> ReassemblyReport:
        key = f"{line.seq_id}:{line.channel}:{line.total_frag}"
        bucket = self._buckets.get(key)
        if bucket is None:
            bucket = FragmentBucket(seq_key=key, total=line.total_frag)
            self._buckets[key] = bucket
        err = bucket.add(line)
        if err:
            return ReassemblyReport(False, err, key, "", 0)
        if not bucket.complete():
            got = len(bucket.parts)
            return ReassemblyReport(
                False,
                f"等待分片 {got}/{bucket.total}",
                key,
                "",
                0,
            )
        armored = bucket.merged_payload()
        fill = bucket.merged_fill_bits()
        del self._buckets[key]
        return ReassemblyReport(True, "拼装完成", key, armored, fill)

    def pending_keys(self) -> list[str]:
        return list(self._buckets.keys())