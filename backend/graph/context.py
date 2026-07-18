"""Request-scoped context for agent calls: thread_id, callbacks, optional metadata."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any

from langchain_core.callbacks import BaseCallbackHandler


def _build_langfuse_callbacks() -> list[BaseCallbackHandler]:
    """Return Langfuse callbacks when configured; otherwise return an empty list without raising."""
    secret = (os.getenv("LANGFUSE_SECRET_KEY") or "").strip()
    public = (os.getenv("LANGFUSE_PUBLIC_KEY") or "").strip()
    if not secret or not public:
        print("[langfuse] LANGFUSE_SECRET_KEY / LANGFUSE_PUBLIC_KEY not configured; skipping Langfuse callback.")
        return []
    try:
        # Langfuse v3 expects configuration through environment variables or the client.
        # CallbackHandler no longer receives public_key / secret_key / host parameters.
        from langfuse import get_client
        from langfuse.langchain import CallbackHandler as LangfuseCallbackHandler
        # Initialize Langfuse client
        langfuse = get_client()
        base_url = (os.getenv("LANGFUSE_BASE_URL") or "").strip() or None
        environment = (os.getenv("LANGFUSE_ENV") or "").strip() or "default"
        print(
            "[langfuse] Initializing LangfuseCallbackHandler",
            "base_url=",
            base_url,
            "environment=",
            environment,
        )
        # Authentication and environment configuration come from LANGFUSE_* variables.
        handler = LangfuseCallbackHandler()
        print("[langfuse] LangfuseCallbackHandler created:", handler)
        return [handler]
    except Exception as exc:
        print("[langfuse] Failed to initialize LangfuseCallbackHandler:", repr(exc))
        return []


@dataclass
class RequestContext:
    """Request-scoped context shared by the API and graph layers."""

    thread_id: str
    """Matches session_id and links checkpointer state with traces."""
    callbacks: list[BaseCallbackHandler] = field(default_factory=list)
    """Callbacks used for this request, such as Langfuse, passed into invoke/astream."""
    request_id: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def with_langfuse(self) -> RequestContext:
        """Append a Langfuse handler when configured and return a new context."""
        extra = _build_langfuse_callbacks()
        if not extra:
            return self
        return RequestContext(
            thread_id=self.thread_id,
            callbacks=[*self.callbacks, *extra],
            request_id=self.request_id,
            metadata=dict(self.metadata),
        )


def build_request_context(
    thread_id: str,
    *,
    request_id: str | None = None,
    metadata: dict[str, Any] | None = None,
    include_langfuse: bool = True,
) -> RequestContext:
    """Build a RequestContext, optionally adding Langfuse callbacks."""
    ctx = RequestContext(
        thread_id=thread_id,
        callbacks=[],
        request_id=request_id,
        metadata=metadata or {},
    )
    if include_langfuse:
        ctx = ctx.with_langfuse()
    return ctx
