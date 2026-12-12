def test_login_success(client):
    res = client.post("/api/auth/login", json={"login": "ais01", "password": "ais01"})
    assert res.status_code == 200
    body = res.json()
    assert body["ok"] is True
    assert body["profile"]["login"] == "ais01"


def test_login_fail(client):
    res = client.post("/api/auth/login", json={"login": "ais01", "password": "wrong"})
    assert res.json()["ok"] is False