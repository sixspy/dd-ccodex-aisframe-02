"""pytest 夹具。"""
from __future__ import annotations

import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "test_aisframe.sqlite"


@pytest.fixture()
def client(tmp_path, monkeypatch):
    db = tmp_path / "aisframe.sqlite"
    monkeypatch.setenv("AISFRAME_DB", str(db))
    monkeypatch.setenv("AISFRAME_FIXTURES", str(ROOT / "fixtures"))
    monkeypatch.setenv("PYTHONPATH", str(ROOT / "backend"))
    from aisframe.api.deps import _STORE, _AUTH
    import aisframe.api.deps as deps

    deps._STORE = None
    deps._AUTH = None
    deps._SESSIONS._tokens.clear()

    from aisframe.app import app

    with TestClient(app) as test_client:
        yield test_client

    deps._STORE = None
    deps._AUTH = None