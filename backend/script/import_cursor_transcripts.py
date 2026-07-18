import json
import os
from pathlib import Path
from typing import List, Dict, Tuple


# Root directory where Cursor stores local projects.
CURSOR_PROJECTS_ROOT = Path(r"C:\Users\Jimmy\.cursor\projects")

# Target sessions directory for this project.
TARGET_SESSIONS_DIR = Path(
    r"d:\LLM Project\langchain-miniopenclaw-main\backend\memory_module_v1\sessions"
)
TARGET_SESSIONS_DIR.mkdir(parents=True, exist_ok=True)


def file_times_to_timestamps(path: Path) -> Tuple[float, float]:
    """
    Convert file creation and modification times into Unix timestamps.
    On Windows, st_ctime is creation time and st_mtime is last modification time.
    """
    stat = path.stat()
    created_at = stat.st_ctime
    updated_at = stat.st_mtime
    return created_at, updated_at


def load_messages_from_jsonl(jsonl_path: Path) -> List[Dict]:
    """
    Extract plain-text user and assistant messages from a Cursor JSONL transcript.
    Keep only message.content items whose type is "text".
    """
    messages: List[Dict] = []

    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue

            role = row.get("role")
            if role not in {"user", "assistant"}:
                continue

            msg = row.get("message") or {}
            content_items = msg.get("content") or []

            texts: List[str] = []
            for item in content_items:
                if item.get("type") == "text" and "text" in item:
                    texts.append(str(item["text"]))

            if not texts:
                continue

            text = "\n\n".join(texts).strip()
            if not text:
                continue

            messages.append({"role": role, "content": text})

    return messages


def guess_title(messages: List[Dict], session_id: str) -> str:
    """
    Use the first user message as the title prefix, or fall back to a generated title.
    """
    for m in messages:
        if m.get("role") == "user":
            text = str(m.get("content", "")).strip()
            if text:
                return text[:20]

    return f"Imported Cursor session {session_id}"


def import_one_jsonl(jsonl_path: Path) -> None:
    """
    Convert one uuid.jsonl file into a project session JSON file.
    """
    session_id = jsonl_path.stem  # uuid.jsonl -> uuid

    messages = load_messages_from_jsonl(jsonl_path)
    if not messages:
        return

    created_at, updated_at = file_times_to_timestamps(jsonl_path)
    title = guess_title(messages, session_id)

    session_record: Dict = {
        "id": session_id,
        "title": title,
        "created_at": created_at,
        "updated_at": updated_at,
        "compressed_context": "",
        "messages": messages,
    }

    out_path = TARGET_SESSIONS_DIR / f"{session_id}.json"

    # Avoid duplicate imports by skipping sessions that already exist.
    if out_path.exists():
        print(f"Skip existing session: {out_path}")
        return

    out_path.write_text(
        json.dumps(session_record, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Imported {jsonl_path} -> {out_path}")


def main() -> None:
    """
    Traverse Cursor projects and import each project's main session JSONL.
    Rules:
      - Read only agent-transcripts/<uuid>/<uuid>.jsonl.
      - Ignore child-agent records under subagents.
    """
    if not CURSOR_PROJECTS_ROOT.exists():
        print(f"Cursor projects root not found: {CURSOR_PROJECTS_ROOT}")
        return

    for project_dir in CURSOR_PROJECTS_ROOT.iterdir():
        if not project_dir.is_dir():
            continue

        agent_dir = project_dir / "agent-transcripts"
        if not agent_dir.exists():
            continue

        print(f"Scanning project: {project_dir}")

        for sub in agent_dir.iterdir():
            if not sub.is_dir():
                continue

            # Shape: agent-transcripts/<uuid>/<uuid>.jsonl
            main_jsonl = sub / f"{sub.name}.jsonl"
            if main_jsonl.exists():
                import_one_jsonl(main_jsonl)


if __name__ == "__main__":
    main()
