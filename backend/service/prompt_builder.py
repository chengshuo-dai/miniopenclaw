from __future__ import annotations

from pathlib import Path

from config import get_settings
from memory_module_v2.service.config import get_memory_backend, get_memory_v2_inject_mode

SYSTEM_COMPONENTS: tuple[tuple[str, str], ...] = (
    ("Skills Snapshot", "skills/SKILLS_SNAPSHOT.md"),
    ("Soul", "workspace/SOUL.md"),
    ("Identity", "workspace/IDENTITY.md"),
    ("User Profile", "workspace/USER.md"),
    ("Agents Guide", "workspace/AGENTS.md"),
)

_MEMORY_V1_PATH = "memory_module_v1/long_term_memory/MEMORY.md"

_MEMORY_HINTS = {
    "off": None,
    "v1_rag": (
        "<!-- Long-term Memory -->\n"
        "Long-term memory will be dynamically injected through retrieval. "
        "Prioritize MEMORY snippets retrieved for the current turn, and do not assume unretrieved memories are still valid."
    ),
    "v2_tool": (
        "<!-- Long-term Memory (v2) -->\n"
        "You can use the `search_memory` tool to retrieve cross-session long-term memory.\n"
        "Call this tool when the user refers to previous discussions, prior solutions, or historical context.\n"
        "Retrieval results include verbatim evidence from past conversations; prefer those snippets when answering."
    ),
    "v2_always": (
        "<!-- Long-term Memory (v2) -->\n"
        "The system automatically retrieves long-term memory and injects relevant historical snippets before each turn.\n"
        "Prefer injected evidence snippets for history-related answers, and do not assume non-injected memories are still valid."
    ),
}


def _truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + "\n...[truncated]"


def _read_component(base_dir: Path, relative_path: str, limit: int) -> str:
    path = base_dir / relative_path
    if not path.exists():
        return f"[missing component: {relative_path}]"
    return _truncate(path.read_text(encoding="utf-8"), limit)


def _get_memory_hint_key() -> str:
    backend = get_memory_backend()
    if backend == "v1":
        return "v1_rag"
    if backend == "v2":
        mode = get_memory_v2_inject_mode()
        return "v2_tool" if mode == "tool" else "v2_always"
    return "off"


def build_system_prompt(base_dir: Path) -> str:
    settings = get_settings()
    parts: list[str] = []

    for label, relative_path in SYSTEM_COMPONENTS:
        content = _read_component(base_dir, relative_path, settings.component_char_limit)
        parts.append(f"<!-- {label} -->\n{content}")

    hint_key = _get_memory_hint_key()

    if hint_key == "off" or hint_key == "v1_rag":
        v1_content = _read_component(base_dir, _MEMORY_V1_PATH, settings.component_char_limit)
        if hint_key == "v1_rag":
            parts.append(_MEMORY_HINTS["v1_rag"])
        else:
            parts.append(f"<!-- Long-term Memory -->\n{v1_content}")

    memory_hint = _MEMORY_HINTS.get(hint_key)
    if memory_hint and hint_key.startswith("v2_"):
        parts.append(memory_hint)

    return "\n\n".join(parts)
