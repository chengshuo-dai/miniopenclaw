from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from graph.agent import agent_manager
from service.memory_indexer import memory_indexer
from tools.skills_scanner import refresh_snapshot, scan_skills

router = APIRouter()

ALLOWED_PREFIXES = (
    "workspace/",
    "memory/",
    "memory_module_v1/long_term_memory/",
    "skills/",
    "knowledge/",
)
ALLOWED_ROOT_FILES = {
    "skills/SKILLS_SNAPSHOT.md",
    "memory_module_v1/long_term_memory/MEMORY.md",
}


class SaveFileRequest(BaseModel):
    path: str = Field(..., min_length=1)
    content: str


_DEFAULT_TEMPLATES: dict[str, str] = {
    "workspace/AGENTS.md": "# Agents Guide\n\nDescribe each agent's responsibilities, style, and operating conventions here.\n",
    "workspace/IDENTITY.md": "# Workspace Identity\n\nDefine the workspace vision, values, and overall style here.\n",
    "workspace/SOUL.md": "# Soul\n\nDescribe this AI's operating principles, long-term goals, and behavioral constraints here.\n",
    "workspace/USER.md": "# User Profile\n\nRecord user personas, needs, and preferences here.\n",
    "memory_module_v1/long_term_memory/MEMORY.md": "# Long-term Memory\n\nAppend important long-term memory notes here.\n",
}


def _resolve_path(relative_path: str) -> Path:
    if agent_manager.base_dir is None:
        raise HTTPException(status_code=503, detail="Agent manager is not initialized")

    normalized = relative_path.replace("\\", "/").strip("/")

    # Backward compatibility for older frontend requests to "SKILLS_SNAPSHOT.md" or "MEMORY.md".
    if normalized == "SKILLS_SNAPSHOT.md":
        normalized = "skills/SKILLS_SNAPSHOT.md"
    elif normalized == "MEMORY.md":
        normalized = "memory_module_v1/long_term_memory/MEMORY.md"

    if normalized not in ALLOWED_ROOT_FILES and not normalized.startswith(ALLOWED_PREFIXES):
        raise HTTPException(status_code=400, detail="Path is not in the editable whitelist")

    candidate = (agent_manager.base_dir / normalized).resolve()
    base_dir = agent_manager.base_dir.resolve()
    if base_dir not in candidate.parents and candidate != base_dir:
        raise HTTPException(status_code=400, detail="Path traversal detected")
    return candidate


@router.get("/files")
async def read_file(path: str = Query(..., min_length=1)) -> dict[str, str]:
    file_path = _resolve_path(path)
    if not file_path.exists():
        # Create default templates for key system files to avoid repeated frontend 404s.
        normalized = path.replace("\\", "/").strip("/")
        default_content = _DEFAULT_TEMPLATES.get(normalized)
        if default_content is not None:
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(default_content, encoding="utf-8")
        else:
            raise HTTPException(status_code=404, detail="File not found")
    return {
        "path": path.replace("\\", "/"),
        "content": file_path.read_text(encoding="utf-8"),
    }


@router.post("/files")
async def save_file(payload: SaveFileRequest) -> dict[str, Any]:
    file_path = _resolve_path(payload.path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(payload.content, encoding="utf-8")

    normalized = payload.path.replace("\\", "/")
    if normalized in {
        # "memory/MEMORY.md",
        "memory_module_v1/long_term_memory/MEMORY.md",
    }:
        memory_indexer.rebuild_index()
    if normalized.startswith("skills/"):
        refresh_snapshot(agent_manager.base_dir)

    return {"ok": True, "path": normalized}


@router.get("/skills")
async def list_skills() -> list[dict[str, str]]:
    if agent_manager.base_dir is None:
        raise HTTPException(status_code=503, detail="Agent manager is not initialized")
    return [skill.__dict__ for skill in scan_skills(agent_manager.base_dir)]
