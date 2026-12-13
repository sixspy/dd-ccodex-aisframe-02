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

# ---------------------------------------------------------------------------
# 跳号断片口径（aisframe-02）
#
# 海事岸台对「多片 VDM 分片序号跳变」只能拍板一种口径，且一经落库不得改口：
#   quarantine_draft（乙路径，默认）：跳号分片剥入拼装草稿廊留证计数，
#       同批中序号连续且校验全过的合规多片电文照常升入正式航迹册。
#   batch_reject（甲路径）：只要批次内检出跳号断层，整批分片连坐作废，
#       正式航迹册零增，同批单帧也不放行。
# 口径只在冷启动首次落库时由环境变量决定；之后以站内落库记录为准。
# ---------------------------------------------------------------------------
FRAG_SKIP_SCOPE = "frag_skip"

FRAG_SKIP_POLICY_LABELS = {
    "quarantine_draft": "乙·跳号草稿廊留证，合规多片照常升册",
    "batch_reject": "甲·跳号整批连坐拒拼，正式航迹册零增",
}

FRAG_SKIP_POLICIES = tuple(FRAG_SKIP_POLICY_LABELS)


def default_frag_skip_policy() -> str:
    """冷启动默认口径（仅在站内尚无拍板记录时生效）。"""
    raw = (os.environ.get("AISFRAME_FRAG_SKIP_POLICY") or "quarantine_draft").strip()
    return raw if raw in FRAG_SKIP_POLICIES else "quarantine_draft"


def _env_int(name: str, default: int, lower: int, upper: int) -> int:
    try:
        value = int(os.environ.get(name, str(default)))
    except (TypeError, ValueError):
        return default
    return max(lower, min(upper, value))


def _env_float(name: str, default: float, lower: float, upper: float) -> float:
    try:
        value = float(os.environ.get(name, str(default)))
    except (TypeError, ValueError):
        return default
    return max(lower, min(upper, value))


# 拼装缓冲的内存当班上限：任何时刻只保留有限个未齐套桶与有限个分片。
FRAG_MAX_PENDING_BUCKETS = _env_int("AISFRAME_FRAG_MAX_BUCKETS", 256, 8, 4096)
FRAG_MAX_PENDING_PARTS = _env_int("AISFRAME_FRAG_MAX_PARTS", 4096, 64, 65536)
FRAG_MAX_PARTS_PER_BUCKET = _env_int("AISFRAME_FRAG_MAX_PARTS_PER_BUCKET", 64, 2, 64)
FRAG_MAX_FRAGMENTS = _env_int("AISFRAME_FRAG_MAX_FRAGMENTS", 32, 2, 64)
FRAG_BUCKET_TTL_SECONDS = _env_float("AISFRAME_FRAG_BUCKET_TTL", 120.0, 5.0, 3600.0)
FRAG_MAX_QUARANTINE_STREAMS = _env_int("AISFRAME_FRAG_MAX_QUARANTINE", 512, 16, 8192)
FRAG_EVIDENCE_DETAIL_LIMIT = _env_int("AISFRAME_FRAG_DETAIL_LIMIT", 512, 64, 4096)
ASSEMBLY_DRAFT_ROW_CAP = _env_int("AISFRAME_ASSEMBLY_ROW_CAP", 2000, 100, 20000)
