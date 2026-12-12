"""数据访问。"""
from __future__ import annotations

import hashlib
import json
import secrets
import uuid
from datetime import datetime, timezone

from aisframe.store.sqlite_store import SqliteStore


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class OperatorRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def ensure_seed(self, login: str, password: str, display_name: str) -> None:
        conn = self.store.connect()
        row = conn.execute("SELECT id FROM operators WHERE login=?", (login,)).fetchone()
        if row:
            return
        digest = hashlib.sha256(password.encode("utf-8")).hexdigest()
        conn.execute(
            "INSERT INTO operators(login,password_hash,display_name) VALUES (?,?,?)",
            (login, digest, display_name),
        )
        conn.commit()

    def verify(self, login: str, password: str) -> dict | None:
        conn = self.store.connect()
        row = conn.execute(
            "SELECT id,login,display_name,password_hash FROM operators WHERE login=?",
            (login,),
        ).fetchone()
        if row is None:
            return None
        digest = hashlib.sha256(password.encode("utf-8")).hexdigest()
        if digest != row["password_hash"]:
            return None
        return {"id": int(row["id"]), "login": row["login"], "display_name": row["display_name"]}


class SessionRepo:
    def __init__(self) -> None:
        self._tokens: dict[str, dict] = {}

    def issue(self, profile: dict) -> str:
        token = secrets.token_urlsafe(24)
        self._tokens[token] = profile
        return token

    def lookup(self, token: str | None) -> dict | None:
        if not token:
            return None
        return self._tokens.get(token)


class IngestRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def create_job(self, operator_id: int, source_name: str) -> str:
        key = uuid.uuid4().hex[:12]
        conn = self.store.connect()
        conn.execute(
            """INSERT INTO ingest_jobs(job_key,operator_id,source_name,line_count,ok_count,fail_count,created_at)
               VALUES (?,?,?,0,0,0,?)""",
            (key, operator_id, source_name, _utc_now()),
        )
        conn.commit()
        return key

    def finish_job(self, job_key: str, line_count: int, ok_count: int, fail_count: int) -> None:
        conn = self.store.connect()
        conn.execute(
            """UPDATE ingest_jobs SET line_count=?, ok_count=?, fail_count=? WHERE job_key=?""",
            (line_count, ok_count, fail_count, job_key),
        )
        conn.commit()

    def job_detail(self, job_key: str) -> dict | None:
        conn = self.store.connect()
        row = conn.execute("SELECT * FROM ingest_jobs WHERE job_key=?", (job_key,)).fetchone()
        if row is None:
            return None
        return dict(row)

    def list_recent(self, limit: int = 20) -> list[dict]:
        conn = self.store.connect()
        rows = conn.execute(
            "SELECT * FROM ingest_jobs ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]


class MessageRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def insert_message(
        self,
        job_key: str | None,
        seq_key: str,
        channel: str,
        message_type: int | None,
        mmsi: int | None,
        payload: bytes,
        decoded: dict,
        status: str,
    ) -> None:
        conn = self.store.connect()
        job_id = None
        if job_key:
            row = conn.execute("SELECT id FROM ingest_jobs WHERE job_key=?", (job_key,)).fetchone()
            if row:
                job_id = int(row["id"])
        conn.execute(
            """INSERT INTO vdm_messages(job_id,seq_key,channel,message_type,mmsi,payload_hex,decode_json,status,created_at)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (
                job_id,
                seq_key,
                channel,
                message_type,
                mmsi,
                payload.hex(),
                json.dumps(decoded, ensure_ascii=False),
                status,
                _utc_now(),
            ),
        )
        conn.commit()

    def list_recent(self, limit: int = 30) -> list[dict]:
        conn = self.store.connect()
        rows = conn.execute(
            "SELECT id,seq_key,channel,message_type,mmsi,status,created_at FROM vdm_messages ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]


class SlotRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def upsert(self, slot_key: str, mmsi: int, message_type: int, status: str) -> None:
        conn = self.store.connect()
        conn.execute(
            """INSERT INTO slot_rows(slot_key,mmsi,message_type,status,updated_at)
               VALUES (?,?,?,?,?)
               ON CONFLICT(slot_key) DO UPDATE SET mmsi=excluded.mmsi, message_type=excluded.message_type,
               status=excluded.status, updated_at=excluded.updated_at""",
            (slot_key, mmsi, message_type, status, _utc_now()),
        )
        conn.commit()

    def list_all(self, limit: int = 80) -> list[dict]:
        conn = self.store.connect()
        rows = conn.execute(
            "SELECT slot_key,mmsi,message_type,status,updated_at FROM slot_rows ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]


class TrackRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def insert_point(
        self,
        mmsi: int,
        layer: str,
        latitude: float | None,
        longitude: float | None,
        sog_knots: float | None,
        cog_deg: float | None,
        utc_label: str,
    ) -> None:
        conn = self.store.connect()
        conn.execute(
            """INSERT INTO track_points(mmsi,layer,latitude,longitude,sog_knots,cog_deg,utc_label,created_at)
               VALUES (?,?,?,?,?,?,?,?)""",
            (mmsi, layer, latitude, longitude, sog_knots, cog_deg, utc_label, _utc_now()),
        )
        conn.commit()

    def list_by_layer(self, layer: str, limit: int = 100) -> list[dict]:
        conn = self.store.connect()
        rows = conn.execute(
            """SELECT mmsi,layer,latitude,longitude,sog_knots,cog_deg,utc_label,created_at
               FROM track_points WHERE layer=? ORDER BY id DESC LIMIT ?""",
            (layer, limit),
        ).fetchall()
        return [dict(r) for r in rows]