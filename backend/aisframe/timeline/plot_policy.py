"""雷达绘图队列策略。"""
from __future__ import annotations

from aisframe.settings import PLOT_QUOTA


def evaluate_plot_queue(rows: list[dict]) -> dict:
    count = len(rows)
    over = count > PLOT_QUOTA
    return {
        "count": count,
        "quota": PLOT_QUOTA,
        "over_quota": over,
        "display_green": not over,
        "policy_hint": "硬拒绘" if over else "正常绘图",
    }