"""Short-term memory: LangChain/LangGraph checkpointer keyed by thread_id.

Supports InMemorySaver by default and AsyncPostgresSaver when CHECKPOINTER=postgres.
When using Postgres, call init_checkpointer_async() during app startup to set up tables and connections.
"""

from __future__ import annotations

import asyncio
import os
from typing import Any

from langgraph.checkpoint.memory import InMemorySaver

# Default to in-memory storage; use AsyncPostgresSaver when CHECKPOINTER=postgres.
_default_saver: Any = None
_postgres_cm: Any = None  # Keep the AsyncPostgresSaver context manager alive so connections stay open.
_init_lock = asyncio.Lock()


def _use_postgres() -> bool:
    return os.getenv("CHECKPOINTER", "memory").strip().lower() == "postgres"


def _postgres_dsn() -> str:
    dsn = os.getenv("POSTGRES_DSN", "").strip()
    if dsn:
        return dsn
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.getenv("POSTGRES_PASSWORD", "postgres")
    db = os.getenv("POSTGRES_DB", "postgres")
    return f"postgresql://{user}:{password}@{host}:{port}/{db}"


def get_checkpointer() -> Any:
    """Return the configured checkpointer singleton.

    Postgres mode requires init_checkpointer_async() to be called first.
    """
    global _default_saver
    if _default_saver is not None:
        return _default_saver
    if _use_postgres():
        raise RuntimeError(
            "CHECKPOINTER=postgres requires init_checkpointer_async() during app startup and langgraph-checkpoint-postgres installed"
        )
    _default_saver = InMemorySaver()
    return _default_saver


async def init_checkpointer_async() -> None:
    """Initialize tables/connections for Postgres mode, or InMemorySaver otherwise."""
    global _default_saver, _postgres_cm
    async with _init_lock:
        await _init_checkpointer_nolock()


async def _init_checkpointer_nolock() -> None:
    global _default_saver, _postgres_cm
    if _default_saver is not None:
        return
    if _use_postgres():
        try:
            from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

            dsn = _postgres_dsn()
            _postgres_cm = AsyncPostgresSaver.from_conn_string(dsn)
            _default_saver = await _postgres_cm.__aenter__()
            await _default_saver.setup()
        except ImportError as e:
            raise RuntimeError(
                "CHECKPOINTER=postgres requires: pip install langgraph-checkpoint-postgres"
            ) from e
    else:
        _default_saver = InMemorySaver()


async def reconnect_checkpointer_async() -> None:
    """Rebuild the checkpointer connection after database restarts or stale connections."""
    global _default_saver, _postgres_cm
    async with _init_lock:
        old_cm = _postgres_cm
        _default_saver = None
        _postgres_cm = None
        if old_cm is not None:
            try:
                await old_cm.__aexit__(None, None, None)
            except Exception:
                # The old connection may already be broken; ignore close errors and rebuild.
                pass
        await _init_checkpointer_nolock()
