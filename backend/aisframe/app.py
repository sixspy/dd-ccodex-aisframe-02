"""uvicorn 入口。"""
from __future__ import annotations

from aisframe.api.routes import create_app

app = create_app()