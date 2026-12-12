"""运行配置。"""
from __future__ import annotations

import os
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def db_path() -> Path:
    raw = os.environ.get("AISFRAME_DB", "data/aisframe.sqlite")
    path = Path(raw)
    if not path.is_absolute():
        path = repo_root() / path
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def fixtures_dir() -> Path:
    raw = os.environ.get("AISFRAME_FIXTURES", "fixtures")
    path = Path(raw)
    if not path.is_absolute():
        path = repo_root() / path
    return path


SESSION_COOKIE = "aisframe_session"
PLOT_QUOTA = 500
TIMELINE_SLOT_MS = 1000