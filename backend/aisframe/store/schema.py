"""SQLite 表结构。"""
from __future__ import annotations

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS operators (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    display_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ingest_jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_key TEXT NOT NULL UNIQUE,
    operator_id INTEGER NOT NULL,
    source_name TEXT NOT NULL,
    line_count INTEGER NOT NULL,
    ok_count INTEGER NOT NULL,
    fail_count INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (operator_id) REFERENCES operators(id)
);

CREATE TABLE IF NOT EXISTS vdm_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER,
    seq_key TEXT NOT NULL,
    channel TEXT NOT NULL,
    message_type INTEGER,
    mmsi INTEGER,
    payload_hex TEXT NOT NULL,
    decode_json TEXT NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (job_id) REFERENCES ingest_jobs(id)
);

CREATE TABLE IF NOT EXISTS slot_rows (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slot_key TEXT NOT NULL UNIQUE,
    mmsi INTEGER NOT NULL,
    message_type INTEGER NOT NULL,
    status TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS track_points (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mmsi INTEGER NOT NULL,
    layer TEXT NOT NULL,
    latitude REAL,
    longitude REAL,
    sog_knots REAL,
    cog_deg REAL,
    utc_label TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS assembly_drafts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    seq_key TEXT NOT NULL,
    part_count INTEGER NOT NULL,
    status TEXT NOT NULL,
    detail TEXT NOT NULL,
    complete INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_assembly_drafts_id ON assembly_drafts(id);

CREATE TABLE IF NOT EXISTS station_policies (
    scope TEXT PRIMARY KEY,
    policy TEXT NOT NULL,
    label TEXT NOT NULL,
    decided_by TEXT NOT NULL,
    decided_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS memory_high_water (
    scope TEXT PRIMARY KEY,
    peak_buckets INTEGER NOT NULL,
    peak_parts INTEGER NOT NULL,
    cap_buckets INTEGER NOT NULL,
    cap_parts INTEGER NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gap_batches (
    job_key TEXT PRIMARY KEY,
    policy TEXT NOT NULL,
    gap_streams INTEGER NOT NULL,
    formal_added INTEGER NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS assembly_stats (
    scope TEXT PRIMARY KEY,
    evicted INTEGER NOT NULL,
    rejected INTEGER NOT NULL,
    quarantined INTEGER NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stream_ledger (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fingerprint TEXT NOT NULL UNIQUE,
    seq_key TEXT NOT NULL,
    status TEXT NOT NULL,
    job_key TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""