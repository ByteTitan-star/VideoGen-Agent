"""Agent pipeline progress helpers for the VideoGen-Agent WebUI."""

from __future__ import annotations

from app.models import const

VGA_AGENT_STAGE_DEFS = (
    {
        "key": "script",
        "label_key": "Agent Stage Script",
        "icon": "📝",
        "done_at": 10,
        "is_active": lambda progress: progress < 10,
    },
    {
        "key": "material",
        "label_key": "Agent Stage Material",
        "icon": "🎞️",
        "done_at": 50,
        "is_active": lambda progress: (10 <= progress < 20) or (40 <= progress < 50),
    },
    {
        "key": "voice",
        "label_key": "Agent Stage Voice",
        "icon": "🗣️",
        "done_at": 30,
        "is_active": lambda progress: 20 <= progress < 30,
    },
    {
        "key": "subtitle",
        "label_key": "Agent Stage Subtitle",
        "icon": "📜",
        "done_at": 40,
        "is_active": lambda progress: 30 <= progress < 40,
    },
    {
        "key": "compose",
        "label_key": "Agent Stage Compose",
        "icon": "🎬",
        "done_at": 100,
        "is_active": lambda progress: 50 <= progress < 100,
    },
    {
        "key": "publish",
        "label_key": "Agent Stage Publish",
        "icon": "📤",
        "done_at": 100,
        "is_active": lambda progress: False,
    },
)

FAILED_STAGE_TO_AGENT = {
    "preflight": "script",
    "script": "script",
    "terms": "material",
    "audio": "voice",
    "subtitle": "subtitle",
    "materials": "material",
    "video": "compose",
    "scheduling": "compose",
    "webui_worker": "compose",
}


def resolve_agent_stage_statuses(task) -> list[str]:
    """Map task progress/state to per-stage UI statuses."""
    progress = max(0, min(100, int((task or {}).get("progress", 0) or 0)))
    state = (task or {}).get("state")
    failed_stage = str((task or {}).get("failed_stage") or "").strip()
    cross_post_state = (task or {}).get("cross_post_state")
    failed_agent = FAILED_STAGE_TO_AGENT.get(failed_stage)
    failed_index = None
    if state == const.TASK_STATE_FAILED and failed_agent:
        for index, stage in enumerate(VGA_AGENT_STAGE_DEFS):
            if stage["key"] == failed_agent:
                failed_index = index
                break

    statuses: list[str] = []
    for index, stage in enumerate(VGA_AGENT_STAGE_DEFS):
        key = stage["key"]
        if failed_index is not None:
            if index < failed_index:
                statuses.append("done")
            elif index == failed_index:
                statuses.append("failed")
            else:
                statuses.append("pending")
            continue

        if key == "publish":
            if cross_post_state in {
                const.CROSS_POST_STATE_PENDING,
                const.CROSS_POST_STATE_PROCESSING,
            }:
                statuses.append("active")
            elif cross_post_state == const.CROSS_POST_STATE_COMPLETE:
                statuses.append("done")
            elif cross_post_state == const.CROSS_POST_STATE_FAILED:
                statuses.append("failed")
            elif state == const.TASK_STATE_COMPLETE:
                statuses.append("idle")
            else:
                statuses.append("idle")
            continue

        if state == const.TASK_STATE_COMPLETE and progress >= 100:
            statuses.append("done")
        elif progress >= stage["done_at"]:
            statuses.append("done")
        elif stage["is_active"](progress):
            statuses.append("active")
        else:
            statuses.append("pending")

    return statuses
