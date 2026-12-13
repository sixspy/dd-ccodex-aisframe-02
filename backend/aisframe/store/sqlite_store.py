"""SQLite 连接封装（线程安全）。

FastAPI 的同步端点在线程池中执行，并发推送必须串行化写入，否则同一跳号流
可能被两路请求交叉写坏。这里统一用可重入锁包住连接与语句执行。
"""
from __future__ import annotations

import threading
from pathlib import Path

from aisframe.store.schema import SCHEMA_SQL


class SqliteStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._conn = None
        self.lock = threading.RLock()

    def connect(self):
        with self.lock:
            if self._conn is None:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                import sqlite3

                self._conn = sqlite3.connect(
                    str(self.path), check_same_thread=False, timeout=30.0
                )
                self._conn.row_factory = sqlite3.Row
                self._conn.executescript(SCHEMA_SQL)
                self._migrate(self._conn)
            return self._conn

    def execute(self, sql: str, params=()):
        with self.lock:
            conn = self.connect()
            cur = conn.execute(sql, params)
            conn.commit()
            return cur

    def query(self, sql: str, params=()):
        with self.lock:
            conn = self.connect()
            return conn.execute(sql, params).fetchall()

    @staticmethod
    def _columns(conn, table: str) -> set[str]:
        rows = conn.execute(f"PRAGMA table_info({table})").fetchall()
        return {str(row["name"]) for row in rows}

    def _migrate(self, conn) -> None:
        """就地补齐旧库缺失的列（只增不改，保留既有账目）。"""
        wanted = {
            "track_points": {"source_seq": "TEXT NOT NULL DEFAULT ''"},
            "assembly_drafts": {
                "channel": "TEXT NOT NULL DEFAULT ''",
                "total_frag": "INTEGER NOT NULL DEFAULT 0",
                "expected_num": "INTEGER NOT NULL DEFAULT 0",
                "gap_at": "INTEGER NOT NULL DEFAULT 0",
                "occurrences": "INTEGER NOT NULL DEFAULT 0",
                "complete": "INTEGER NOT NULL DEFAULT 0",
            },
            "vdm_messages": {"source_seq": "TEXT NOT NULL DEFAULT ''"},
        }
        for table, cols in wanted.items():
            existing = self._columns(conn, table)
            for name, decl in cols.items():
                if name not in existing:
                    conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {decl}")
        conn.execute(
            """CREATE UNIQUE INDEX IF NOT EXISTS idx_assembly_drafts_seq
               ON assembly_drafts(seq_key)"""
        )
        conn.commit()

    def close(self) -> None:
        with self.lock:
            if self._conn is not None:
                self._conn.close()
                self._conn = None
