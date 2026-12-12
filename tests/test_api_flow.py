from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _login(client):
    res = client.post("/api/auth/login", json={"login": "ais01", "password": "ais01"})
    assert res.json()["ok"]


def test_health(client):
    res = client.get("/api/health")
    assert res.json()["service"] == "aisframe"


def test_protected_registry(client):
    res = client.get("/api/bitregistry/faults")
    assert res.status_code == 401
    _login(client)
    res = client.get("/api/bitregistry/faults")
    body = res.json()
    assert body["ok"]
    assert len(body["items"]) == 15


def test_ingest_fixture_file(client):
    _login(client)
    sample = (ROOT / "fixtures" / "vdm_samples.txt").read_text(encoding="utf-8")
    files = {"file": ("vdm_samples.txt", sample, "text/plain")}
    data = {"source_name": "pytest", "strict_crc": "true"}
    res = client.post("/api/ingest/upload", data=data, files=files)
    body = res.json()
    assert body["ok"], body
    assert body["outcome"]["ok_count"] >= 1