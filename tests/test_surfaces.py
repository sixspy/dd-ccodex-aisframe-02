"""三面收口：分片定序面 / 时隙航迹册 / 拼装状态灯必须同时满足选定口径。"""
from __future__ import annotations

from fastapi.testclient import TestClient

from aisframe.armoring.nmea_crc import checksum_body
from aisframe.store.repos import AssemblyDraftRepo, PolicyRepo, TrackRepo

PART1 = "55?MbV02;H;s<HtKR20EHE:8DP@T4@Dn2222222216L961O5Gf0NSQEp6ClRp0"
PART3 = "55555555555555550"


def _vdm(total, num, seq, channel, payload, fill=0):
    body = f"!AIVDM,{total},{num},{seq},{channel},{payload},{fill}"
    return f"{body}*{checksum_body(body + '*00')}"


GAP_BATCH = "\n".join(
    [
        _vdm(3, 1, "5", "A", PART1, 0),
        _vdm(3, 3, "5", "A", PART3, 2),
    ]
)


def _login(client):
    assert client.post(
        "/api/auth/login", json={"login": "ais01", "password": "ais01"}
    ).json()["ok"]


def _upload(client, text):
    return client.post(
        "/api/ingest/upload",
        data={"source_name": "AIS-FRG-02", "strict_crc": "true"},
        files={"file": ("rec.txt", text, "text/plain")},
    ).json()


def test_surfaces_all_report_consistent(client):
    _login(client)
    assert client.post("/api/policy/frag-skip", json={"policy": "batch_reject"}).json()["ok"]
    body = _upload(client, GAP_BATCH)
    out = body["outcome"]
    assert out["formal_added"] == 0
    lamp = client.get("/api/assembly/lamp").json()
    assert lamp["display_green"] is False  # 有跳号草稿，灯不示绿
    assert lamp["state"] == "gap_quarantine"
    assert lamp["surfaces"]["track_book"]["ok"] is True
    assert lamp["surfaces"]["assembly_lamp"]["ok"] is True
    assert lamp["surfaces"]["fragment_ordering"]["ok"] is True
    assert lamp["surfaces_ok"] is True


def test_leak_into_track_book_turns_surface_red(client):
    _login(client)
    client.post("/api/policy/frag-skip", json={"policy": "quarantine_draft"})
    _upload(client, GAP_BATCH)
    # 人为把跳号流的一个点写进正式册，模拟「泄漏」：航迹面必须报未过，灯不得示绿
    from aisframe.api.deps import get_store

    TrackRepo(get_store()).insert_point(
        111111111, "formal", 1.0, 2.0, 3.0, 4.0, "leak", source_seq="5:A:3"
    )
    lamp = client.get("/api/assembly/lamp").json()
    assert lamp["surfaces"]["track_book"]["ok"] is False
    assert lamp["surfaces"]["track_book"]["leaked"]
    assert lamp["surfaces_ok"] is False
    assert lamp["display_green"] is False


def test_gap_draft_marked_complete_turns_lamp_red(client):
    _login(client)
    client.post("/api/policy/frag-skip", json={"policy": "quarantine_draft"})
    _upload(client, GAP_BATCH)
    from aisframe.api.deps import get_store

    store = get_store()
    store.execute("UPDATE assembly_drafts SET complete=1 WHERE seq_key='5:A:3'")
    lamp = client.get("/api/assembly/lamp").json()
    assert lamp["surfaces"]["assembly_lamp"]["ok"] is False
    assert lamp["surfaces"]["fragment_ordering"]["ok"] is False
    assert lamp["display_green"] is False


def test_policy_cannot_be_flipped_via_api(client):
    _login(client)
    assert client.post("/api/policy/frag-skip", json={"policy": "batch_reject"}).json()["ok"]
    second = client.post("/api/policy/frag-skip", json={"policy": "quarantine_draft"}).json()
    assert second["ok"] is False
    assert second["current"]["policy"] == "batch_reject"
    assert client.get("/api/policy/frag-skip").json()["current"]["policy"] == "batch_reject"


def test_clean_batch_green(client):
    _login(client)
    ok = _vdm(1, 1, "", "A", "13HOI:0P0000VOHLCnHQKwvL05Ip", 0)
    out = _upload(client, ok)["outcome"]
    assert out["formal_added"] == 1
    lamp = client.get("/api/assembly/lamp").json()
    assert lamp["display_green"] is True
    assert lamp["surfaces_ok"] is True


def test_assembly_drafts_endpoint_exposes_gap_only(client):
    _login(client)
    client.post("/api/policy/frag-skip", json={"policy": "quarantine_draft"})
    _upload(client, GAP_BATCH)
    body = client.get("/api/assembly/drafts").json()
    keys = [row["seq_key"] for row in body["gap_items"]]
    assert "5:A:3" in keys
    assert body["counts"]["quarantine_rows"] >= 1
    assert body["policy"]["policy"] == "quarantine_draft"
    # 跳号草稿不得标记为齐套
    assert all(row["complete"] == 0 for row in body["gap_items"])


def test_real_browser_pages_render(client):
    _login(client)
    for path in ("/", "/api/help", "/api/bitregistry/faults", "/api/fields/registry"):
        assert client.get(path).status_code == 200
