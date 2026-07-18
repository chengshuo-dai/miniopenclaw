"""LangChain tools for memory_module_v2: search_memory, distill_session."""

from __future__ import annotations

import json
from typing import Any, Optional

from langchain_core.tools import tool

from ..domain.enums import SearchMode
from ..domain.models import MemorySearchFilters
from ..service.api import distill_session as _distill_session
from ..service.api import get_exchange as _get_exchange
from ..service.api import search_memory as _search_memory


@tool
def search_memory(
    query: str,
    mode: str = "hybrid_cross",
    top_k: int = 5,
    session_ids: Optional[str] = None,
) -> str:
    """Search cross-session long-term memory for history relevant to the current question.

    Searches all historical sessions by default. Call this when the user refers to
    previous discussions, earlier solutions, or context that may live in memory.

    Args:
        query: Search query describing what to find.
        mode: Retrieval mode: "hybrid_cross" (recommended), "dense_distilled", or "keyword_verbatim".
        top_k: Number of results to return. Default is 5.
        session_ids: Optional comma-separated session IDs. Omit to search all sessions.
    """
    filters = None
    if session_ids:
        filters = MemorySearchFilters(session_ids=session_ids.split(","))

    try:
        search_mode = SearchMode(mode)
    except ValueError:
        search_mode = SearchMode.HYBRID_CROSS

    response = _search_memory(
        query=query,
        mode=search_mode,
        top_k=top_k,
        filters=filters,
    )

    if not response.hits:
        return "No relevant memory found."

    parts: list[str] = []
    for hit in response.hits:
        part = (
            f"[#{hit.rank}] session={hit.session_id[:8]}… "
            f"ply={hit.ply_start}-{hit.ply_end} "
            f"score={hit.scores.get('fused', 0):.3f}\n"
            f"{hit.verbatim_snippet[:600]}"
        )
        if hit.files_touched:
            part += f"\nFiles: {', '.join(hit.files_touched[:5])}"
        parts.append(part)

    return "\n\n---\n\n".join(parts)


@tool
def distill_session_tool(
    session_id: str,
    force: bool = False,
) -> str:
    """Distill a conversation session into structured memory objects.

    Args:
        session_id: The session ID to distill.
        force: Force re-distillation even if already processed.
    """
    result = _distill_session(session_id, force=force)

    output = {
        "session_id": result.session_id,
        "exchanges_total": result.exchanges_total,
        "exchanges_new": result.exchanges_new,
        "objects_created": result.objects_created,
        "errors": len(result.errors),
    }
    return json.dumps(output, ensure_ascii=False)


def get_memory_tools() -> list:
    """Return the list of memory v2 tools for agent registration."""
    return [search_memory, distill_session_tool]
