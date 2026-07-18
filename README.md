# Mini-OpenClaw

Mini-OpenClaw is a local, file-first, auditable AI agent workspace. It keeps conversations and evidence on disk, adds structured long-term memory, and exposes the agent's prompt, tools, memory retrieval, and safety checks for inspection.

## What It Solves

- Stores conversations and evidence as local JSON files.
- Uses `memory_module_v2` for structured distillation and hybrid retrieval.
- Supports a Guardian pre-agent filter through LangChain middleware for prompt-injection and policy-risk checks.
- Uses `SKILL.md` files as a lightweight capability orchestration layer.
- Builds the system prompt from editable local workspace files.
- Optionally integrates Langfuse for prompt, tool, memory, and trace observability.

## Screenshots

### Workspace

![](./page_show1.png)
![](./Snipaste_2026-03-18_21-42-43.png)

### Prompt-Attack Defense

![](./guardain_test.png)
![](./guardain_test_langfuse.png)

### Distilled Memory Examples

![](./database_schema.png)

## Who This Is For

This project is intended for developers who want to learn from, extend, and customize a practical local agent workspace.

## Roadmap Ideas

- Study Claude Code-style mechanisms such as conversation compression, subagent assignment, and system prompt optimization.
- Add scheduled jobs, heartbeat checks, and related background automation.

## Why This Project

- **Auditable by default:** sessions live in `sessions/*.json`; memory objects and evidence can be traced back to exact turns; vector and BM25 indexes are rebuildable caches; Langfuse can provide end-to-end query tracing.
- **Layered memory:** v2 separates searchable structured objects from original verbatim evidence, so hits can jump back to source text instead of relying only on generated summaries.
- **Production-shaped agent stack:** built on LangChain 1.x `create_agent`, with optional Guardian filtering, conversation summarization middleware, Postgres checkpointer support, and Langfuse tracing.
- **Skills as documentation:** skills are regular directories with `SKILL.md` files and a generated snapshot, which keeps extension and review lightweight.

## Current Capabilities

- **Streaming chat:** FastAPI + SSE stream tokens, tool calls, and multi-segment responses.
- **Session persistence:** each turn is written to `backend/memory_module_v1/sessions/*.json`.
- **Long-term memory:** `backend/memory_module_v2/` provides structured distillation, evidence drilldown, and `dense + BM25 + fusion` hybrid retrieval. A separate `DISTILL_*` model can be configured to reduce main-model token use.
- **Skill system:** the agent reads the skills snapshot first and loads full `SKILL.md` files only when needed.
- **Three-panel workspace:** session list, chat area, and file inspector for editing Memory, Skills, and Workspace files.
- **Memory injection modes:** `tool`, `always`, and `off`.
- **Safety and operations:**
  - **Guardian:** a lightweight model checks user input before agent execution. Configure `GUARDIAN_PROVIDER`, timeout, and fail-open or fail-closed behavior with `GUARDIAN_FAIL_MODE`.
  - **Short-term conversation compression:** optional `SummarizationMiddleware` compresses older messages after a configurable threshold.
  - **State persistence:** optional Postgres LangGraph checkpointer for restoring multi-turn state.
  - **Observability:** optional Langfuse keys and host configuration enable tracing.

## Tech Stack

### Backend

- Python 3.10+
- FastAPI
- LangChain 1.x (`create_agent` plus optional middleware)
- OpenAI-compatible multi-provider Chat and Embedding APIs
- Langfuse
- Pgvector

### Frontend

- Next.js 14 App Router
- React 18 and TypeScript
- Tailwind CSS
- Monaco Editor

### Default Model Configuration

The defaults can be overridden in `backend/config/.env`.

- LLM: `zhipu` / `glm-5`
- Embedding: `bailian` / `text-embedding-v4`

Supported chat providers include `zhipu`, `bailian`, `deepseek`, and OpenAI-compatible `openai`. Embeddings commonly use Bailian/DashScope or OpenAI-compatible providers.

## Quick Start

### Requirements

- Python 3.10+
- Node.js 18+
- npm
- Optional: Langfuse and Postgres with pgvector. If you run Langfuse locally, you can reuse its Postgres service if the image includes pgvector.

### Start the Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `backend/config/.env.example` to `backend/config/.env`, then fill in API keys and model settings.

Start the API from the `backend` directory:

```bash
uvicorn app:app --host 0.0.0.0 --port 8002 --reload
```

### Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:7788](http://localhost:7788).

## Five-Minute Tour

1. Send a regular message and watch the streamed response.
2. Open the Inspector and review the session and related files.
3. Create or edit a skill, then check whether the next turn follows its `SKILL.md`.
4. Set `MEMORY_BACKEND=v2`, then ask a question that depends on earlier context. Try `MEMORY_V2_INJECT=tool` and `MEMORY_V2_INJECT=always`.
5. Compare the session JSON with the v2 memory tables and retrieval hits to confirm that data is stored and traceable.

## What Is `memory_module_v2`?

`memory_module_v2` is a structured long-term memory layer. Instead of putting everything directly into a vector store, it separates:

- **Index layer:** searchable structured memory objects.
- **Evidence layer:** original verbatim conversation snippets.

Retrieval flow:

- **dense:** search distilled objects in Postgres pgvector.
- **keyword:** search verbatim evidence with BM25.
- **fusion:** combine rankings with RRF or weighted scoring.

This makes it easier for the agent and UI to show source-backed answers. Memory can be governed, rebuilt, and incrementally updated. BM25 directories, shards, and rebuild thresholds can be tuned with `BM25_*` environment variables.

### Memory Switch

```env
MEMORY_BACKEND=v2
```

v2 injection mode:

```env
MEMORY_V2_INJECT=tool
MEMORY_V2_INJECT_TOP_K=3
```

| Value | Meaning |
| --- | --- |
| `tool` | Registers `search_memory`; the agent decides when to retrieve memory. |
| `always` | Automatically retrieves and injects memory context every turn. |
| `off` | Disables automatic agent-side memory injection while keeping memory APIs available. |

Optional distillation model:

```env
# DISTILL_PROVIDER=...
# DISTILL_MODEL=...
# DISTILL_API_KEY=...
# DISTILL_BASE_URL=...
```

### v2 Feature Summary

- Structured distillation from session to exchange to object.
- Evidence drilldown with `session_id` and turn ranges.
- Pgvector + BM25 + fusion ranking.
- Idempotent writes, rebuild support, and threshold controls.
- Source, score, and drilldown metadata for debugging.

### Guardian

Guardian is a pre-agent safety check. It can be disabled during local setup:

```env
GUARDIAN_ENABLED=false
```

Common settings in `backend/config/.env`:

```env
GUARDIAN_ENABLED=true
GUARDIAN_PROVIDER=openai
GUARDIAN_MODEL=gpt-4.1-mini
GUARDIAN_TIMEOUT_MS=1500
GUARDIAN_FAIL_MODE=closed
# closed: block when Guardian fails; open: allow when Guardian fails
```

The block response can be customized with `GUARDIAN_BLOCK_MESSAGE`.

### Optional Summarization and Checkpointer

See `backend/config/.env.example` for `SUMMARIZATION_ENABLED`, `SUMMARIZATION_TRIGGER_MESSAGES`, `SUMMARIZATION_KEEP_MESSAGES`, and `CHECKPOINTER` / `POSTGRES_DSN` settings.

## Project Structure

```text
miniOpenClaw-main/
├── backend/
│   ├── api/                  # Chat, sessions, files, compression, config, tokens
│   ├── config/               # Settings loader, runtime config.json, .env
│   ├── graph/                # Agent factory, LLM, Guardian, Checkpointer
│   ├── tools/                # terminal / python_repl / fetch_url / read_file
│   ├── workspace/            # SOUL / IDENTITY / USER / AGENTS prompt components
│   ├── skills/               # Skill directories centered on SKILL.md
│   ├── memory_module_v1/     # Legacy long-term memory and session files
│   ├── memory_module_v2/     # Distillation, Postgres, pgvector, BM25, fusion retrieval
│   ├── storage/              # Cache and index data
│   └── app.py                # FastAPI entry point
└── frontend/
    └── src/
        ├── app/
        ├── components/
        └── lib/
```

## Core Concepts

### 1. Files as Memory

- Sessions are the source of truth: `memory_module_v1/sessions/*.json`.
- `memory_module_v2` distills sessions into searchable objects while retaining evidence links.
- Vector and BM25 indexes are rebuildable caches.

### 2. Skills as Plugins

Skills are directories with `SKILL.md` files, such as `backend/skills/get_weather/SKILL.md`. The agent reads `SKILLS_SNAPSHOT.md` first, then loads full skill files only when a task requires them.

### 3. Explainable Prompts

The system prompt is assembled per request from files such as:

- `skills/SKILLS_SNAPSHOT.md`
- `workspace/SOUL.md`
- `workspace/IDENTITY.md`
- `workspace/USER.md`
- `workspace/AGENTS.md`
- memory retrieval context when enabled

Editing these files changes the prompt source without changing Python business logic.

## Credits

- The `memory_module_v2` idea is inspired by [Structured Distillation for Personalized Agent Memory](https://arxiv.org/abs/2603.13017).
- The initial project direction references [lyxhnu/langchain-miniopenclaw](https://github.com/lyxhnu/langchain-miniopenclaw).
