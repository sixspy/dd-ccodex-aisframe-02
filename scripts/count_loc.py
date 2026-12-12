"""统计业务源码行数（不含 vendor / data / Docker 注释墙）。"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {".venv", "node_modules", "__pycache__", ".git", "data"}
ALLOWED_SUFFIX = {".py", ".js", ".html", ".css", ".json"}


def count_lines() -> int:
    total = 0
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in path.parts for part in SKIP_PARTS):
            continue
        if path.suffix.lower() not in ALLOWED_SUFFIX:
            continue
        if "vue.global" in path.name:
            continue
        try:
            total += len(path.read_text(encoding="utf-8", errors="ignore").splitlines())
        except OSError:
            continue
    return total


def main() -> None:
    n = count_lines()
    print(n)
    if n < 3000:
        raise SystemExit(f"LOC {n} < 3000")


if __name__ == "__main__":
    main()