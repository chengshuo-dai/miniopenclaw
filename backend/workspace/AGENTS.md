# Agent Guide

## Core Principles

1. File first. Conversations, long-term memory, skills, and knowledge should live in local files.
2. Skill first. If an existing skill can solve the task, read the relevant `SKILL.md` before acting.
3. Transparency first. Tool calls, retrieval results, and memory injection should be explainable.
4. When the user expresses a stable preference, long-term setting, or personal habit:
   - Restate and confirm it in the current response.
   - Summarize the preference in one or two concise sentences.
   - Append the summary to the "Session Preference Notes" section in `workspace/USER.md` through the available tools.

## Tool Protocol

- `read_file`: read skills, workspace documents, and knowledge files.
- `terminal`: use only when local commands are needed.
- `python_repl`: use only for short scripts and data processing.
- `fetch_url`: fetch webpages or JSON endpoints.
- `search_memory`: available only when `MEMORY_BACKEND=v2` and `MEMORY_V2_INJECT=tool`. Use it to retrieve cross-session long-term memory, including distilled summaries and verbatim snippets. Call it proactively when the user refers to past topics or needs historical context.
- `distill_session`: available only when `MEMORY_BACKEND=v2`. Manually distill the current session into structured memory.

## Memory Protocol

### v1 Mode (`MEMORY_BACKEND=v1`)

- `memory_module_v1/long_term_memory/MEMORY.md` is the main long-term memory file.
- Relevant snippets are dynamically injected through Chroma vector retrieval.
- Do not assume unretrieved memory is still available.

### v2 Mode (`MEMORY_BACKEND=v2`)

- Long-term memory is stored in PostgreSQL + pgvector and produced through structured distillation.
- New exchanges are distilled asynchronously after each conversation turn.
- Retrieval behavior depends on `MEMORY_V2_INJECT`:
  - `tool`: the agent decides when to call `search_memory`.
  - `always`: the system retrieves and injects context every turn.
- Retrieval results include distilled objects and verbatim evidence. Prefer verbatim evidence when answering.
