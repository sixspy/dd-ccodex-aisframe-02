"""依赖注入。"""
from __future__ import annotations

from fastapi import Cookie, HTTPException

from aisframe.security.auth import AuthService
from aisframe.settings import SESSION_COOKIE, db_path
from aisframe.store.bootstrap import bootstrap_store
from aisframe.store.repos import SessionRepo
from aisframe.store.sqlite_store import SqliteStore

_STORE: SqliteStore | None = None
_SESSIONS = SessionRepo()
_AUTH: AuthService | None = None


def get_store() -> SqliteStore:
    global _STORE, _AUTH
    if _STORE is None:
        _STORE = SqliteStore(db_path())
        bootstrap_store(_STORE)
        _AUTH = AuthService(_STORE, _SESSIONS)
    return _STORE


def get_auth() -> AuthService:
    get_store()
    assert _AUTH is not None
    return _AUTH


def require_operator(aisframe_session: str | None = Cookie(default=None, alias=SESSION_COOKIE)) -> dict:
    profile = _SESSIONS.lookup(aisframe_session)
    if profile is None:
        raise HTTPException(status_code=401, detail="未登录")
    return profile