"""aisframe-02 · 分片序号跳变禁拼装升航迹。"""
from __future__ import annotations

import threading

import pytest

from aisframe.armoring.nmea_crc import checksum_body
from aisframe.store.repos import (
    AssemblyDraftRepo,
    GapBatchRepo,
    MemoryHighWaterRepo,
    OperatorRepo,
    PolicyRepo,
    TrackRepo,
)
from aisframe.store.sqlite_store import SqliteStore
from aisframe.vdm.parser import VdmLine, parse_vdm_line
from aisframe.vdm.reassembler import DONE, PENDING, QUARANTINE, VdmReassembler

PART1 = "55?MbV02;H;s<HtKR20EHE:8DP@T4@Dn2222222216L961O5Gf0NSQEp6ClRp0"
PART2 = "88888888888888880"
PART3 = "55555555555555550"
SINGLE = "!AIVDM,1,1,,A,13HOI:0P0000VOHLCnHQKwvL05Ip,0*23"


def vdm(total: int, num: int, seq: str, channel: str, payload: str, fill: int = 0) -> str:
    body = f"!AIVDM,{total},{num},{seq},{channel},{payload},{fill}"
    return f"{body}*{checksum_body(body + '*00')}"


# 合规 2 片流（升正式）+ 跳号 3 片流（1→3，丢第 2 片）+ 合规单帧
GAP_BATCH = "\n".join(
    [
        vdm(2, 1, "4", "B", PART1, 0),
        vdm(2, 2, "4", "B", PART2, 2),
        vdm(3, 1, "5", "A", PART1, 0),
        vdm(3, 3, "5", "A", PART3, 2),
        SINGLE,
    ]
)

# 只有合规流
CLEAN_BATCH = "\n".join(
    [
        vdm(2, 1, "4", "B", PART1, 0),
        vdm(2, 2, "4", "B", PART2, 2),
        SINGLE,
    ]
)


def _line(total: int, num: int, seq: str, channel: str = "A") -> VdmLine:
    return parse_vdm_line(vdm(total, num, seq, channel, PART1))


@pytest.fixture()
def store(tmp_path):
    st = SqliteStore(tmp_path / "ais.sqlite")
    st.connect()
    OperatorRepo(st).ensure_seed("op", "op", "值班员")
    return st


def _pipeline(store):
    from aisframe.ingest.pipeline import IngestPipeline

    return IngestPipeline(store)


# ---------------------------------------------------------------------------
# 拼装器：跳号禁拼装
# ---------------------------------------------------------------------------
def test_reassembler_rejects_out_of_order_fragment():
    engine = VdmReassembler()
    r1 = engine.ingest(_line(3, 1, "9"))
    assert r1.outcome == PENDING and not r1.ok
    r3 = engine.ingest(_line(3, 3, "9"))
    assert r3.outcome == QUARANTINE
    assert not r3.ok and not r3.can_promote
    assert r3.armored == ""
    assert r3.evidence and r3.evidence["complete"] is False
    assert engine.pending_keys() == []


def test_reassembler_never_marks_gap_complete():
    engine = VdmReassembler()
    engine.ingest(_line(3, 1, "q"))
    engine.ingest(_line(3, 3, "q"))
    engine.ingest(_line(3, 2, "q"))  # 迟到的中间片不得补成齐套
    assert DONE not in [engine.ingest(_line(3, 1, "q")).outcome]


def test_reassembler_clean_stream_completes():
    engine = VdmReassembler()
    assert engine.ingest(_line(2, 1, "c")).outcome == PENDING
    done = engine.ingest(_line(2, 2, "c"))
    assert done.outcome == DONE and done.can_promote


def test_reassembler_memory_capped_under_storm():
    engine = VdmReassembler(max_buckets=32, max_parts=64, bucket_ttl=10_000)
    for i in range(2000):
        engine.ingest(_line(3, 1, f"s{i}"))
    for i in range(2000):
        engine.ingest(_line(3, 3, f"g{i}"))
    stats = engine.buffer_stats()
    assert stats["pending_buckets"] <= 32
    assert stats["pending_parts"] <= 64
    assert stats["peak_buckets"] <= 32
    assert stats["quarantine_streams"] <= 512


# ---------------------------------------------------------------------------
# 乙路径：跳号草稿留证 + 合规多片照常升册
# ---------------------------------------------------------------------------
def test_quarantine_policy_gap_goes_to_draft_and_clean_promotes(store):
    assert PolicyRepo(store).decide("quarantine_draft", "op")[0]
    out = _pipeline(store).run(1, "AIS-FRG-02", GAP_BATCH, strict_crc=True)
    assert out.policy == "quarantine_draft"
    assert out.gap_streams == 1
    assert out.formal_added == 2  # 合规 2 片流 + 单帧
    drafts = AssemblyDraftRepo(store).counts()
    assert drafts["quarantine_rows"] == 1
    gap_rows = AssemblyDraftRepo(store).list_recent(only_gaps=True)
    assert gap_rows[0]["seq_key"] == "5:A:3"
    assert gap_rows[0]["complete"] == 0
    assert gap_rows[0]["gap_at"] == 3 and gap_rows[0]["expected_num"] == 2
    formals = TrackRepo(store).list_by_layer("formal")
    assert {r["source_seq"] for r in formals} == {"4:B:2", "-:A:1"}
    batches = GapBatchRepo(store).list_recent()
    assert batches[0]["policy"] == "quarantine_draft"
    assert batches[0]["formal_added"] == 2


def test_quarantine_policy_gap_stream_never_reaches_formal(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    _pipeline(store).run(1, "frg", GAP_BATCH, strict_crc=True)
    formals = TrackRepo(store).list_by_layer("formal")
    assert all(r["source_seq"] != "5:A:3" for r in formals)


# ---------------------------------------------------------------------------
# 甲路径：整批连坐作废、正式册零增、同批单帧也不放行
# ---------------------------------------------------------------------------
def test_batch_reject_voids_whole_batch(store):
    assert PolicyRepo(store).decide("batch_reject", "op")[0]
    out = _pipeline(store).run(1, "frg", GAP_BATCH, strict_crc=True)
    assert out.policy == "batch_reject"
    assert out.voided is True
    assert out.formal_added == 0
    assert TrackRepo(store).counts() == {}
    assert TrackRepo(store).list_by_layer("formal") == []
    # 同批单帧亦不放行
    assert all(r["seq_key"] != "-:A:1" for r in
               __import__("aisframe.store.repos", fromlist=["MessageRepo"]).MessageRepo(store).list_recent())
    rows = AssemblyDraftRepo(store).list_recent()
    statuses = {r["seq_key"]: r["status"] for r in rows}
    assert statuses["5:A:3"].startswith("batch_reject")
    assert all(r["complete"] == 0 for r in rows)


def test_batch_reject_only_triggers_on_gap(store):
    PolicyRepo(store).decide("batch_reject", "op")
    out = _pipeline(store).run(1, "clean", CLEAN_BATCH, strict_crc=True)
    assert out.voided is False
    assert out.formal_added == 2
    assert TrackRepo(store).counts().get("formal") == 2


# ---------------------------------------------------------------------------
# 口径一经拍板不得改口
# ---------------------------------------------------------------------------
def test_policy_is_irrevocable(store):
    repo = PolicyRepo(store)
    ok, current, _ = repo.decide("quarantine_draft", "op")
    assert ok and current["decided"]
    ok2, current2, msg = repo.decide("batch_reject", "op")
    assert ok2 is False
    assert current2["policy"] == "quarantine_draft"
    assert "不得改口" in msg
    # 同口径重复拍板幂等
    ok3, current3, _ = repo.decide("quarantine_draft", "op")
    assert ok3 and current3["policy"] == "quarantine_draft"


# ---------------------------------------------------------------------------
# 争用：双路并发推同一跳号流，不得两边都升册
# ---------------------------------------------------------------------------
def test_concurrent_gap_streams_only_one_ledger(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    results = []

    def push():
        out = _pipeline(store).run(1, "concurrent", GAP_BATCH, strict_crc=True)
        results.append(out)

    threads = [threading.Thread(target=push) for _ in range(6)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    total_formal = sum(o.formal_added for o in results)
    assert total_formal == 2  # 只有第一路真正升册，其余判重
    assert TrackRepo(store).counts().get("formal") == 2
    assert sum(o.duplicate_streams for o in results) >= 5
    assert all(o.gap_streams == 1 for o in results)


def test_concurrent_clean_streams_idempotent(store):
    results = []

    def push():
        results.append(_pipeline(store).run(1, "c", CLEAN_BATCH, strict_crc=True))

    threads = [threading.Thread(target=push) for _ in range(6)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sum(o.formal_added for o in results) == 2
    assert TrackRepo(store).counts().get("formal") == 2


# ---------------------------------------------------------------------------
# 内存当班上限
# ---------------------------------------------------------------------------
def test_memory_high_water_within_cap_under_gap_storm(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    lines = []
    for i in range(400):
        lines.append(vdm(3, 1, str(i), "A", PART1, 0))
        lines.append(vdm(3, 3, str(i), "A", PART3, 2))
    out = _pipeline(store).run(1, "storm", "\n".join(lines), strict_crc=True)
    assert out.gap_streams == 400
    assert out.formal_added == 0
    assert out.memory["within_cap"] is True
    assert out.memory["peak_buckets"] <= out.memory["cap_buckets"]
    high = MemoryHighWaterRepo(store).current()
    assert high["within_cap"] is True
    # 草稿廊按上限裁剪，不会无界增长
    assert AssemblyDraftRepo(store).counts()["total"] <= 2000


# ---------------------------------------------------------------------------
# 校验未过的分片不得顶替合格分片凑齐套
# ---------------------------------------------------------------------------
def test_crc_failed_fragments_do_not_complete(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    bad = "\n".join(
        [
            "!AIVDM,2,1,40,A," + PART1 + ",0*00",
            "!AIVDM,2,2,40,A," + PART2 + ",2*00",
        ]
    )
    out = _pipeline(store).run(1, "badcrc", bad, strict_crc=True)
    assert out.formal_added == 0
    assert TrackRepo(store).counts() == {}
    assert out.gap_streams == 1


def test_weak_crc_allows_completion(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    bad = "\n".join(
        [
            "!AIVDM,2,1,41,A," + PART1 + ",0*00",
            "!AIVDM,2,2,41,A," + PART2 + ",2*00",
        ]
    )
    out = _pipeline(store).run(1, "weakcrc", bad, strict_crc=False)
    assert out.formal_added == 1


# ---------------------------------------------------------------------------
# 跨批次接续：在途流可续片；不接续即跳号
# ---------------------------------------------------------------------------
def test_inflight_stream_can_continue_in_next_batch(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    first = vdm(3, 1, "30", "A", PART1, 0)
    rest = "\n".join([vdm(3, 2, "30", "A", PART2, 0), vdm(3, 3, "30", "A", PART3, 2)])
    out1 = _pipeline(store).run(1, "b1", first, strict_crc=True)
    assert out1.formal_added == 0 and out1.pending_streams == 1
    out2 = _pipeline(store).run(1, "b2", rest, strict_crc=True)
    assert out2.formal_added == 1
    assert TrackRepo(store).counts().get("formal") == 1


def test_inflight_stream_wrong_successor_is_gap(store):
    PolicyRepo(store).decide("quarantine_draft", "op")
    assert _pipeline(store).run(1, "b1", vdm(3, 1, "31", "A", PART1, 0), True).pending_streams == 1
    out = _pipeline(store).run(1, "b2", vdm(3, 3, "31", "A", PART3, 2), True)
    assert out.gap_streams == 1
    assert out.formal_added == 0


# ---------------------------------------------------------------------------
# 样例夹具
# ---------------------------------------------------------------------------
def test_fixture_frg_02_exists_and_is_gappy():
    from pathlib import Path

    from aisframe.settings import repo_root

    text = (repo_root() / "fixtures" / "ais_frg_02_gap.txt").read_text(encoding="utf-8")
    parsed = [parse_vdm_line(l) for l in text.splitlines() if parse_vdm_line(l)]
    gap_stream = sorted(p.frag_num for p in parsed if p.seq_id == "5")
    assert gap_stream == [1, 3]  # 第 2 片丢失，序号 1 直接跳到 3
    assert all(p.total_frag == 3 for p in parsed if p.seq_id == "5")
