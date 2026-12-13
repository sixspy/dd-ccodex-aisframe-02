"""应用路由。"""
from __future__ import annotations

from dataclasses import asdict

from fastapi import Depends, FastAPI, File, Form, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from aisframe.api.deps import get_auth, get_store, require_operator
from aisframe.api.help_text import help_bundle
from aisframe.bitregistry.narratives import cut_narratives
from aisframe.bitregistry.registry import discover_faults
from aisframe.fields.decoder import decode_common
from aisframe.fields.field_registry_lexicon import export_flat, registry_stats
from aisframe.ingest.pipeline import IngestPipeline, _engine_for
from aisframe.ingest.validators import validate_source_name, validate_text_bulk
from aisframe.settings import (
    FRAG_SKIP_POLICIES,
    FRAG_SKIP_POLICY_LABELS,
    SESSION_COOKIE,
    repo_root,
)
from aisframe.store.repos import (
    AssemblyDraftRepo,
    GapBatchRepo,
    IngestRepo,
    MemoryHighWaterRepo,
    MessageRepo,
    PolicyRepo,
    SlotRepo,
    TrackRepo,
)
from aisframe.timeline.plot_policy import evaluate_plot_queue
from aisframe.timeline.tracks import TrackBook, TrackPoint
from aisframe.armoring.pipeline import armor_pipeline
from aisframe.vdm.parser import parse_vdm_line
from aisframe.vdm.reassembler import VdmReassembler


def _assembly_lamp(store) -> dict:
    """拼装状态灯：三面围绕「跳号断片多片流」同时满足选定口径才允许示绿。

    三面（缺一面即假绿，绝不放行）：
      1. 分片定序面：跳号断片一律未齐套（草稿行 complete 必须为 0）；
      2. 时隙航迹册：正式册/草稿层不得有跳号流落账（零泄漏）；
      3. 拼装状态灯：跳号草稿不得被标成完成齐套。
    只有三面全过、且没有在途未齐套桶时，灯才示绿。
    """
    draft_repo = AssemblyDraftRepo(store)
    counts = draft_repo.counts()
    gap_rows = draft_repo.list_recent(limit=2000, only_gaps=True)
    policy = PolicyRepo(store).current()
    engine = _engine_for(store)
    buf = engine.buffer_stats()
    pending = buf["pending_buckets"]
    quarantine = counts["quarantine_rows"]
    complete = counts["complete_rows"]
    gap_marked_complete = [r["seq_key"] for r in gap_rows if int(r["complete"])]
    leaked = TrackRepo(store).leaked_gap_sources()

    ordering_ok = not gap_marked_complete
    track_book_ok = not leaked
    lamp_ok = not gap_marked_complete

    if quarantine > 0:
        state = "gap_quarantine"
        label = "跳号草稿留证"
    elif pending > 0:
        state = "pending"
        label = "在途未齐套"
    else:
        state = "clean"
        label = "无跳号断片"

    surfaces = {
        "fragment_ordering": {
            "ok": ordering_ok,
            "quarantine_rows": quarantine,
            "detail": (
                "跳号断片全部未齐套，已与正式册隔离"
                if ordering_ok
                else f"跳号断片被标齐套：{gap_marked_complete[:3]}"
            ),
        },
        "track_book": {
            "ok": track_book_ok,
            "leaked": leaked[:10],
            "detail": "正式册/时隙册零跳号落账" if track_book_ok else "跳号流混入航迹册",
        },
        "assembly_lamp": {
            "ok": lamp_ok,
            "complete_rows": complete,
            "detail": (
                "拼装灯未把跳号草稿点成完成"
                if lamp_ok
                else "跳号草稿被点亮成完成齐套"
            ),
        },
    }
    surfaces_ok = ordering_ok and track_book_ok and lamp_ok
    # 只要还有跳号草稿或在途未齐套，灯必不示绿（跳号草稿永不点成完成齐套）
    display_green = surfaces_ok and state == "clean"
    return {
        "state": state,
        "label": label,
        "display_green": display_green,
        "surfaces_ok": surfaces_ok,
        "surfaces": surfaces,
        "policy": policy,
        "quarantine_rows": quarantine,
        "complete_rows": complete,
        "pending_buckets": pending,
        "pending_parts": buf["pending_parts"],
        "buffer": buf,
        "rule": "only_complete_can_promote",
    }


def create_app() -> FastAPI:
    app = FastAPI(title="AIS 帧实验室", version="0.1.0")
    static_root = repo_root() / "static"

    @app.get("/api/health")
    def health():
        return {"ok": True, "service": "aisframe"}

    @app.get("/api/help")
    def help_index():
        return {"ok": True, "items": help_bundle()}

    @app.post("/api/auth/login")
    async def login(payload: dict):
        login_name = str(payload.get("login", "")).strip()
        password = str(payload.get("password", ""))
        result = get_auth().login(login_name, password)
        if result is None:
            return {"ok": False, "message": "账号或口令错误"}
        token, profile = result
        resp = JSONResponse({"ok": True, "profile": profile})
        resp.set_cookie(SESSION_COOKIE, token, httponly=True, samesite="lax")
        return resp

    @app.get("/api/auth/me")
    def me(profile: dict = Depends(require_operator)):
        return {"ok": True, "profile": profile}

    @app.get("/api/bitregistry/faults")
    def bitregistry_faults(profile: dict = Depends(require_operator)):
        return {"ok": True, "items": discover_faults()}

    @app.get("/api/bitregistry/narratives")
    def bitregistry_narratives(profile: dict = Depends(require_operator)):
        return {"ok": True, "items": cut_narratives()}

    @app.get("/api/fields/registry")
    def fields_registry(profile: dict = Depends(require_operator), limit: int = 40):
        return {"ok": True, "stats": registry_stats(), "items": export_flat(limit)}

    # ------------------------------------------------------------------
    # 跳号断片口径：拍板落库，之后不得改口
    # ------------------------------------------------------------------
    @app.get("/api/policy/frag-skip")
    def get_frag_skip_policy(profile: dict = Depends(require_operator)):
        current = PolicyRepo(get_store()).current()
        return {
            "ok": True,
            "current": current,
            "options": [
                {"policy": key, "label": FRAG_SKIP_POLICY_LABELS[key]} for key in FRAG_SKIP_POLICIES
            ],
        }

    @app.post("/api/policy/frag-skip")
    def set_frag_skip_policy(payload: dict, profile: dict = Depends(require_operator)):
        policy = str(payload.get("policy", "")).strip()
        changed, current, message = PolicyRepo(get_store()).decide(
            policy, str(profile.get("login") or profile.get("display_name") or "operator")
        )
        return {"ok": changed, "message": message, "current": current}

    @app.get("/api/assembly/lamp")
    def assembly_lamp(profile: dict = Depends(require_operator)):
        return {"ok": True, **_assembly_lamp(get_store())}

    @app.get("/api/assembly/drafts")
    def assembly_drafts(limit: int = 50, profile: dict = Depends(require_operator)):
        store = get_store()
        return {
            "ok": True,
            "items": AssemblyDraftRepo(store).list_recent(limit),
            "gap_items": AssemblyDraftRepo(store).list_recent(limit, only_gaps=True),
            "counts": AssemblyDraftRepo(store).counts(),
            "lamp": _assembly_lamp(store),
            "memory": MemoryHighWaterRepo(store).current(),
            "batches": GapBatchRepo(store).list_recent(20),
            "policy": PolicyRepo(store).current(),
        }

    @app.get("/api/memory/guard")
    def memory_guard(profile: dict = Depends(require_operator)):
        store = get_store()
        high = MemoryHighWaterRepo(store).current()
        buf = _engine_for(store).buffer_stats()
        return {"ok": True, "high_water": high, "buffer": buf, "within_cap": high["within_cap"]}

    # ------------------------------------------------------------------
    # 摄入
    # ------------------------------------------------------------------
    @app.get("/api/ingest/jobs")
    def ingest_jobs(profile: dict = Depends(require_operator)):
        rows = IngestRepo(get_store()).list_recent()
        return {"ok": True, "items": rows}

    @app.get("/api/ingest/jobs/{job_key}")
    def ingest_job(job_key: str, profile: dict = Depends(require_operator)):
        detail = IngestRepo(get_store()).job_detail(job_key)
        if detail is None:
            return {"ok": False, "message": "作业不存在"}
        return {"ok": True, "job": detail}

    @app.post("/api/ingest/upload")
    async def ingest_upload(
        source_name: str = Form(...),
        strict_crc: bool = Form(True),
        file: UploadFile = File(...),
        profile: dict = Depends(require_operator),
    ):
        raw = await file.read()
        text = raw.decode("utf-8", errors="replace")
        ok_bulk, bulk_msg = validate_text_bulk(text)
        if not ok_bulk:
            return {"ok": False, "message": bulk_msg}
        ok_name, name_or_msg = validate_source_name(source_name)
        if not ok_name:
            return {"ok": False, "message": name_or_msg}
        outcome = IngestPipeline(get_store()).run(
            int(profile["id"]),
            name_or_msg,
            text,
            strict_crc=strict_crc,
            operator_name=str(profile.get("login", "")),
        )
        return {"ok": True, "outcome": asdict(outcome), "lamp": _assembly_lamp(get_store())}

    @app.post("/api/decode/preview")
    async def decode_preview(
        line: str = Form(""),
        strict_crc: bool = Form(True),
        profile: dict = Depends(require_operator),
    ):
        parsed = parse_vdm_line(line)
        if parsed is None:
            return {"ok": False, "message": "无法解析 VDM 行"}
        armor = armor_pipeline(line, parsed.payload, strict_crc=strict_crc)
        if not armor.ok:
            return {"ok": False, "message": armor.message}
        decoded = decode_common(armor.payload)
        return {"ok": True, "decoded": decoded, "fill_report": armor.fill_report}

    @app.post("/api/vdm/reassemble-demo")
    async def reassemble_demo(
        text: str = Form(...),
        profile: dict = Depends(require_operator),
    ):
        engine = VdmReassembler()
        reports = []
        for raw in text.splitlines():
            parsed = parse_vdm_line(raw)
            if parsed is None:
                continue
            reports.append(asdict(engine.ingest(parsed)))
        return {
            "ok": True,
            "reports": reports,
            "pending": engine.pending_keys(),
            "quarantine": engine.quarantine_streams(),
            "buffer": engine.buffer_stats(),
        }

    @app.get("/api/timeline/slots")
    def timeline_slots(profile: dict = Depends(require_operator)):
        rows = SlotRepo(get_store()).list_all()
        return {"ok": True, "items": rows}

    @app.get("/api/timeline/tracks")
    def timeline_tracks(layer: str = "draft", profile: dict = Depends(require_operator)):
        rows = TrackRepo(get_store()).list_by_layer(layer)
        return {"ok": True, "items": rows}

    @app.get("/api/timeline/summary")
    def timeline_summary(profile: dict = Depends(require_operator)):
        store = get_store()
        counts = TrackRepo(store).counts()
        return {
            "ok": True,
            "formal_count": counts.get("formal", 0),
            "draft_count": counts.get("draft", 0),
            "counts": counts,
            "lamp": _assembly_lamp(store),
        }

    @app.get("/api/messages/recent")
    def messages_recent(profile: dict = Depends(require_operator)):
        rows = MessageRepo(get_store()).list_recent()
        return {"ok": True, "items": rows}

    @app.get("/api/plot/board")
    def plot_board(profile: dict = Depends(require_operator)):
        book = TrackBook()
        for row in TrackRepo(get_store()).list_by_layer("formal", limit=200):
            book.formal.setdefault(int(row["mmsi"]), []).append(
                TrackPoint(
                    int(row["mmsi"]),
                    row.get("latitude"),
                    row.get("longitude"),
                    row.get("sog_knots"),
                    row.get("cog_deg"),
                    "formal",
                    str(row.get("utc_label", "")),
                    str(row.get("source_seq", "") or ""),
                )
            )
        for row in TrackRepo(get_store()).list_by_layer("draft", limit=200):
            book.draft.setdefault(int(row["mmsi"]), []).append(
                TrackPoint(
                    int(row["mmsi"]),
                    row.get("latitude"),
                    row.get("longitude"),
                    row.get("sog_knots"),
                    row.get("cog_deg"),
                    "draft",
                    str(row.get("utc_label", "")),
                    str(row.get("source_seq", "") or ""),
                )
            )
        candidates = book.plot_candidates()
        policy = evaluate_plot_queue(candidates)
        return {"ok": True, "policy": policy, "items": candidates, "lamp": _assembly_lamp(get_store())}

    app.mount("/assets", StaticFiles(directory=str(static_root / "assets")), name="assets")

    @app.get("/")
    def index_page():
        return FileResponse(static_root / "index.html")

    return app
