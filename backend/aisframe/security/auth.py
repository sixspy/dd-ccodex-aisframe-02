"""岸台登录。"""
from __future__ import annotations

from aisframe.store.repos import OperatorRepo, SessionRepo
from aisframe.store.sqlite_store import SqliteStore


class AuthService:
    def __init__(self, store: SqliteStore, sessions: SessionRepo) -> None:
        self.operators = OperatorRepo(store)
        self.sessions = sessions

    def login(self, login: str, password: str) -> tuple[str, dict] | None:
        profile = self.operators.verify(login, password)
        if profile is None:
            return None
        token = self.sessions.issue(profile)
        return token, profile