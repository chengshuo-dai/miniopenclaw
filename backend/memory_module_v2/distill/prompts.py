"""Distillation prompts following the "surviving vocabulary" principle."""

from __future__ import annotations

DISTILL_SYSTEM = """\
You are a memory distillation assistant. Compress a conversation exchange into a structured memory object.

Core rule: surviving vocabulary.
1. Use only words and phrases that already appear in the original exchange.
2. Match the source language. If the exchange is in Chinese, write Chinese fields. If it is in English, write English fields.
3. Preserve file paths, identifiers, error messages, and technical terms exactly.
4. Keep the output concise, but stay faithful to the source material.
5. Never invent, rewrite, or introduce terms that do not appear in the original text.
"""

DISTILL_USER_TEMPLATE = """\
Distill the following conversation exchange into a structured memory object.

## Exchange (session_id={session_id}, ply_start={ply_start}, ply_end={ply_end})

{exchange_text}

## Output Requirements

Output one JSON object with these fields. The language must match the original exchange.

- "exchange_core": 1-2 sentences summarizing the user intent and assistant outcome, using only vocabulary from the exchange.
- "specific_context": one concrete detail copied nearly verbatim, such as a code snippet, file path, error message, or configuration detail.
- "rooms": an array of 1-3 room labels. Each item contains:
  - "room_type": "file" | "concept" | "workflow"
  - "room_key": a short snake_case identifier
  - "room_label": a short readable label in the source language
  - "relevance": 0.0 to 1.0

Output ONLY valid JSON, no markdown fences, no explanation.
"""


def build_distill_prompt(
    session_id: str,
    ply_start: int,
    ply_end: int,
    exchange_text: str,
) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": DISTILL_SYSTEM},
        {
            "role": "user",
            "content": DISTILL_USER_TEMPLATE.format(
                session_id=session_id,
                ply_start=ply_start,
                ply_end=ply_end,
                exchange_text=exchange_text[:8000],
            ),
        },
    ]
