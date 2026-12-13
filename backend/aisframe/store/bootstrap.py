"""冷启动种子。"""
from __future__ import annotations

import json
from pathlib import Path

from aisframe.settings import fixtures_dir
from aisframe.store.repos import MessageRepo, OperatorRepo, SlotRepo, TrackRepo
from aisframe.store.sqlite_store import SqliteStore


def bootstrap_store(store: SqliteStore) -> None:
    op = OperatorRepo(store)
    op.ensure_seed("ais01", "ais01", "岸台值班员")
    fixture_path = fixtures_dir() / "seed.json"
    if not fixture_path.is_file():
        return
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    slots = SlotRepo(store)
    for row in payload.get("slots", []):
        slots.upsert(
            str(row["slot_key"]),
            int(row["mmsi"]),
            int(row["message_type"]),
            str(row["status"]),
        )
    tracks = TrackRepo(store)
    for row in payload.get("tracks", []):
        tracks.insert_point(
            int(row["mmsi"]),
            str(row["layer"]),
            row.get("latitude"),
            row.get("longitude"),
            row.get("sog_knots"),
            row.get("cog_deg"),
            str(row["utc_label"]),
            str(row.get("source_seq", "")),
        )
    msgs = MessageRepo(store)
    for row in payload.get("messages", []):
        decoded = row.get("decode", {})
        msgs.insert_message(
            None,
            str(row["seq_key"]),
            str(row["channel"]),
            decoded.get("message_type"),
            decoded.get("mmsi"),
            bytes.fromhex(str(row.get("payload_hex", ""))),
            decoded,
            str(row.get("status", "seed")),
            str(row.get("source_seq", "")),
        )