"""数据访问。"""
from __future__ import annotations

import hashlib
import json
import secrets
import uuid
from datetime import datetime, timezone

from aisframe.settings import (
    ASSEMBLY_DRAFT_ROW_CAP,
    FRAG_EVIDENCE_DETAIL_LIMIT,
    FRAG_MAX_PENDING_BUCKETS,
    FRAG_MAX_PENDING_PARTS,
    FRAG_SKIP_POLICY_LABELS,
    FRAG_SKIP_POLICIES,
    default_frag_skip_policy,
)
from aisframe.store.sqlite_store import SqliteStore


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def stream_fingerprint(seq_key: str, raw_lines: list[str]) -> str:
    """同一条多片流的内容指纹：用于并发重复投片判重，避免双路都升册。

    指纹只取「流身份 + 分片序号集合」，刻意不含校验和与信道大小写，
    这样双路推送同一份录波（哪怕抄写校验不同）仍能被识别为同一条流。
    """
    digest = hashlib.sha256()
    digest.update(seq_key.encode("utf-8"))
    nums = []
    for raw in raw_lines:
        body = raw.strip().split("*", 1)[0]
        parts = body.split(",")
        if len(parts) >= 3:
            nums.append(parts[2])
        digest.update(b"\x00")
        digest.update(body.encode("utf-8"))
    digest.update(b"|")
    digest.update(",".join(sorted(nums)).encode("utf-8"))
    return digest.hexdigest()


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


class PolicyRepo:
    """跳号断片口径的站内拍板记录（一经落库不得改口）。"""

    SCOPE = "frag_skip"

    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def current(self) -> dict:
        rows = self.store.query(
            "SELECT scope,policy,label,decided_by,decided_at FROM station_policies WHERE scope=?",
            (self.SCOPE,),
        )
        if rows:
            row = rows[0]
            return {
                "scope": row["scope"],
                "policy": row["policy"],
                "label": row["label"],
                "decided": True,
                "decided_by": row["decided_by"],
                "decided_at": row["decided_at"],
            }
        policy = default_frag_skip_policy()
        return {
            "scope": self.SCOPE,
            "policy": policy,
            "label": FRAG_SKIP_POLICY_LABELS[policy],
            "decided": False,
            "decided_by": "",
            "decided_at": "",
        }

    def decide(self, policy: str, decided_by: str) -> tuple[bool, dict, str]:
        if policy not in FRAG_SKIP_POLICIES:
            return False, self.current(), "未知口径"
        with self.store.lock:
            existing = self.current()
            if existing["decided"]:
                if existing["policy"] == policy:
                    return True, existing, "口径一致，维持原判"
                return False, existing, "口径已拍板，不得改口"
            self.store.execute(
                """INSERT INTO station_policies(scope,policy,label,decided_by,decided_at)
                   VALUES (?,?,?,?,?)""",
                (self.SCOPE, policy, FRAG_SKIP_POLICY_LABELS[policy], decided_by, _utc_now()),
            )
            return True, self.current(), "口径已拍板落库"


class GapBatchRepo:
    """跳号批次定案账：同批落账结局（口径 + 跳号流数 + 正式册增量）。"""

    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def record(self, job_key: str, policy: str, gap_streams: int, formal_added: int) -> None:
        self.store.execute(
            """INSERT INTO gap_batches(job_key,policy,gap_streams,formal_added,created_at)
               VALUES (?,?,?,?,?)
               ON CONFLICT(job_key) DO UPDATE SET
                   policy=excluded.policy,
                   gap_streams=excluded.gap_streams,
                   formal_added=excluded.formal_added""",
            (job_key, policy, int(gap_streams), int(formal_added), _utc_now()),
        )

    def list_recent(self, limit: int = 30) -> list[dict]:
        rows = self.store.query(
            "SELECT job_key,policy,gap_streams,formal_added,created_at "
            "FROM gap_batches ORDER BY rowid DESC LIMIT ?",
            (limit,),
        )
        return [dict(r) for r in rows]

    def counts(self) -> dict:
        rows = self.store.query(
            "SELECT policy, COUNT(*) AS n, SUM(formal_added) AS added "
            "FROM gap_batches GROUP BY policy"
        )
        return {
            str(r["policy"]): {"batches": int(r["n"]), "formal_added": int(r["added"] or 0)}
            for r in rows
        }


class StreamLedgerRepo:
    """多片流去重账：同一内容指纹只允许登记一次，防双路并发重复升册。"""

    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def claim(self, fingerprint: str, seq_key: str, status: str, job_key: str) -> bool:
        with self.store.lock:
            cur = self.store.execute(
                """INSERT OR IGNORE INTO stream_ledger(fingerprint,seq_key,status,job_key,created_at)
                   VALUES (?,?,?,?,?)""",
                (fingerprint, seq_key, status, job_key, _utc_now()),
            )
            return cur.rowcount > 0

    def lookup(self, fingerprint: str) -> dict | None:
        rows = self.store.query(
            "SELECT fingerprint,seq_key,status,job_key,created_at FROM stream_ledger WHERE fingerprint=?",
            (fingerprint,),
        )
        return dict(rows[0]) if rows else None


class AssemblyDraftRepo:
    """拼装草稿廊：跳号断片留证计数，与正式航迹册分账。"""

    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def record(
        self,
        seq_key: str,
        channel: str,
        total_frag: int,
        expected_num: int,
        gap_at: int,
        arrived: int,
        status: str,
        detail: dict | str,
        complete: bool,
    ) -> None:
        if isinstance(detail, dict):
            payload = json.dumps(detail, ensure_ascii=False, sort_keys=True)
        else:
            payload = str(detail)
        payload = payload[:FRAG_EVIDENCE_DETAIL_LIMIT]
        with self.store.lock:
            self.store.execute(
                """INSERT INTO assembly_drafts
                       (seq_key,channel,total_frag,expected_num,gap_at,part_count,status,detail,
                        complete,occurrences,updated_at)
                   VALUES (?,?,?,?,?,?,?,?,?,1,?)
                   ON CONFLICT(seq_key) DO UPDATE SET
                       channel=excluded.channel,
                       total_frag=excluded.total_frag,
                       expected_num=excluded.expected_num,
                       gap_at=excluded.gap_at,
                       part_count=excluded.part_count,
                       status=excluded.status,
                       detail=excluded.detail,
                       complete=excluded.complete,
                       occurrences=assembly_drafts.occurrences + 1,
                       updated_at=excluded.updated_at""",
                (
                    seq_key,
                    channel,
                    int(total_frag),
                    int(expected_num),
                    int(gap_at),
                    int(arrived),
                    status,
                    payload,
                    1 if complete else 0,
                    _utc_now(),
                ),
            )
            self._trim()

    def _trim(self) -> None:
        self.store.execute(
            """DELETE FROM assembly_drafts WHERE id NOT IN (
                   SELECT id FROM assembly_drafts ORDER BY id DESC LIMIT ?
               )""",
            (ASSEMBLY_DRAFT_ROW_CAP,),
        )

    def get(self, seq_key: str) -> dict | None:
        rows = self.store.query(
            """SELECT seq_key,channel,total_frag,expected_num,gap_at,part_count,status,
                      detail,complete,occurrences,updated_at
               FROM assembly_drafts WHERE seq_key=?""",
            (seq_key,),
        )
        return dict(rows[0]) if rows else None

    def list_recent(self, limit: int = 50, only_gaps: bool = False) -> list[dict]:
        # 以 status 而不是 complete 判定「是否跳号/作废草稿」：即使有人把
        # complete 位写错成 1，也能被三面收口查出并示红。
        where = "WHERE status <> 'complete'" if only_gaps else ""
        rows = self.store.query(
            f"""SELECT seq_key,channel,total_frag,expected_num,gap_at,part_count,status,
                       detail,complete,occurrences,updated_at
                FROM assembly_drafts {where} ORDER BY id DESC LIMIT ?""",
            (limit,),
        )
        return [dict(r) for r in rows]

    def counts(self) -> dict:
        rows = self.store.query(
            "SELECT status, COUNT(*) AS n FROM assembly_drafts GROUP BY status"
        )
        by_status = {str(r["status"]): int(r["n"]) for r in rows}
        total = self.store.query("SELECT COUNT(*) AS n FROM assembly_drafts")[0]["n"]
        complete = self.store.query(
            "SELECT COUNT(*) AS n FROM assembly_drafts WHERE status='complete'"
        )[0]["n"]
        return {
            "by_status": by_status,
            "total": int(total),
            "complete_rows": int(complete),
            "quarantine_rows": int(total) - int(complete),
        }


class MemoryHighWaterRepo:
    """当班内存高水位：记录装配缓冲尖峰是否越过上限。"""

    SCOPE = "frag_buffer"

    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def observe(self, peak_buckets: int, peak_parts: int) -> dict:
        with self.store.lock:
            rows = self.store.query(
                "SELECT peak_buckets,peak_parts FROM memory_high_water WHERE scope=?",
                (self.SCOPE,),
            )
            prev_b = int(rows[0]["peak_buckets"]) if rows else 0
            prev_p = int(rows[0]["peak_parts"]) if rows else 0
            peak_b = max(prev_b, int(peak_buckets))
            peak_p = max(prev_p, int(peak_parts))
            self.store.execute(
                """INSERT INTO memory_high_water
                       (scope,peak_buckets,peak_parts,cap_buckets,cap_parts,updated_at)
                   VALUES (?,?,?,?,?,?)
                   ON CONFLICT(scope) DO UPDATE SET
                       peak_buckets=excluded.peak_buckets,
                       peak_parts=excluded.peak_parts,
                       cap_buckets=excluded.cap_buckets,
                       cap_parts=excluded.cap_parts,
                       updated_at=excluded.updated_at""",
                (
                    self.SCOPE,
                    peak_b,
                    peak_p,
                    FRAG_MAX_PENDING_BUCKETS,
                    FRAG_MAX_PENDING_PARTS,
                    _utc_now(),
                ),
            )
            return self.current()

    def current(self) -> dict:
        rows = self.store.query(
            "SELECT peak_buckets,peak_parts,cap_buckets,cap_parts,updated_at "
            "FROM memory_high_water WHERE scope=?",
            (self.SCOPE,),
        )
        if not rows:
            return {
                "peak_buckets": 0,
                "peak_parts": 0,
                "cap_buckets": FRAG_MAX_PENDING_BUCKETS,
                "cap_parts": FRAG_MAX_PENDING_PARTS,
                "within_cap": True,
                "updated_at": "",
            }
        row = dict(rows[0])
        row["within_cap"] = (
            int(row["peak_buckets"]) <= int(row["cap_buckets"])
            and int(row["peak_parts"]) <= int(row["cap_parts"])
        )
        return row


class IngestRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def create_job(self, operator_id: int, source_name: str) -> str:
        key = uuid.uuid4().hex[:12]
        self.store.execute(
            """INSERT INTO ingest_jobs(job_key,operator_id,source_name,line_count,ok_count,fail_count,created_at)
               VALUES (?,?,?,0,0,0,?)""",
            (key, operator_id, source_name, _utc_now()),
        )
        return key

    def finish_job(self, job_key: str, line_count: int, ok_count: int, fail_count: int) -> None:
        self.store.execute(
            """UPDATE ingest_jobs SET line_count=?, ok_count=?, fail_count=? WHERE job_key=?""",
            (line_count, ok_count, fail_count, job_key),
        )

    def job_detail(self, job_key: str) -> dict | None:
        rows = self.store.query("SELECT * FROM ingest_jobs WHERE job_key=?", (job_key,))
        return dict(rows[0]) if rows else None

    def list_recent(self, limit: int = 20) -> list[dict]:
        rows = self.store.query(
            "SELECT * FROM ingest_jobs ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return [dict(r) for r in rows]


def record_ledger_stat(store: SqliteStore, engine) -> None:
    """把拼装器的当班观测值（高水位/淘汰数）落库，供页面与接口读。"""
    MemoryHighWaterRepo(store).observe(engine.peak_buckets, engine.peak_parts)
    store.execute(
        """INSERT INTO assembly_stats(scope,evicted,rejected,quarantined,updated_at)
           VALUES ('frag',?,?,?,?)
           ON CONFLICT(scope) DO UPDATE SET
               evicted=excluded.evicted,
               rejected=excluded.rejected,
               quarantined=excluded.quarantined,
               updated_at=excluded.updated_at""",
        (int(engine.evicted_buckets), int(engine.rejected_total),
         int(engine.quarantined_total), _utc_now()),
    )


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
        source_seq: str = "",
    ) -> None:
        with self.store.lock:
            job_id = None
            if job_key:
                rows = self.store.query(
                    "SELECT id FROM ingest_jobs WHERE job_key=?", (job_key,)
                )
                if rows:
                    job_id = int(rows[0]["id"])
            self.store.execute(
                """INSERT INTO vdm_messages
                       (job_id,seq_key,channel,message_type,mmsi,payload_hex,decode_json,status,
                        source_seq,created_at)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (
                    job_id,
                    seq_key,
                    channel,
                    message_type,
                    mmsi,
                    payload.hex(),
                    json.dumps(decoded, ensure_ascii=False),
                    status,
                    source_seq,
                    _utc_now(),
                ),
            )

    def list_recent(self, limit: int = 30) -> list[dict]:
        rows = self.store.query(
            "SELECT id,seq_key,channel,message_type,mmsi,status,source_seq,created_at "
            "FROM vdm_messages ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return [dict(r) for r in rows]


class SlotRepo:
    def __init__(self, store: SqliteStore) -> None:
        self.store = store

    def upsert(self, slot_key: str, mmsi: int, message_type: int, status: str) -> None:
        self.store.execute(
            """INSERT INTO slot_rows(slot_key,mmsi,message_type,status,updated_at)
               VALUES (?,?,?,?,?)
               ON CONFLICT(slot_key) DO UPDATE SET mmsi=excluded.mmsi, message_type=excluded.message_type,
               status=excluded.status, updated_at=excluded.updated_at""",
            (slot_key, mmsi, message_type, status, _utc_now()),
        )

    def list_all(self, limit: int = 80) -> list[dict]:
        rows = self.store.query(
            "SELECT slot_key,mmsi,message_type,status,updated_at FROM slot_rows ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return [dict(r) for r in rows]

    def count(self) -> int:
        return int(self.store.query("SELECT COUNT(*) AS n FROM slot_rows")[0]["n"])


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
        source_seq: str = "",
    ) -> None:
        self.store.execute(
            """INSERT INTO track_points
                   (mmsi,layer,latitude,longitude,sog_knots,cog_deg,utc_label,source_seq,created_at)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (mmsi, layer, latitude, longitude, sog_knots, cog_deg, utc_label, source_seq, _utc_now()),
        )

    def list_by_layer(self, layer: str, limit: int = 100) -> list[dict]:
        rows = self.store.query(
            """SELECT mmsi,layer,latitude,longitude,sog_knots,cog_deg,utc_label,source_seq,created_at
               FROM track_points WHERE layer=? ORDER BY id DESC LIMIT ?""",
            (layer, limit),
        )
        return [dict(r) for r in rows]

    def counts(self) -> dict:
        rows = self.store.query(
            "SELECT layer, COUNT(*) AS n FROM track_points GROUP BY layer"
        )
        return {str(r["layer"]): int(r["n"]) for r in rows}

    def leaked_gap_sources(self, limit: int = 20) -> list[dict]:
        """正式/草稿层里凡挂到「未齐套草稿」流键上的落账，都算跳号污染泄漏。"""
        rows = self.store.query(
            """SELECT t.layer AS layer, t.source_seq AS source_seq, COUNT(*) AS n
               FROM track_points t
               JOIN assembly_drafts d ON d.seq_key = t.source_seq
               WHERE d.complete = 0
               GROUP BY t.layer, t.source_seq
               LIMIT ?""",
            (limit,),
        )
        return [dict(r) for r in rows]

    def count_by_source(self, source_seq: str, layer: str) -> int:
        rows = self.store.query(
            "SELECT COUNT(*) AS n FROM track_points WHERE source_seq=? AND layer=?",
            (source_seq, layer),
        )
        return int(rows[0]["n"])
