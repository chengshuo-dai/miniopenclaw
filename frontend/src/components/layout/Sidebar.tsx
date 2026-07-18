"use client";

import { MessageSquare, Plus, Trash2 } from "lucide-react";

import { useAppStore } from "@/lib/store";

function preview(text: string) {
  return text.length > 72 ? `${text.slice(0, 72)}...` : text;
}

export function Sidebar() {
  const {
    sessions,
    currentSessionId,
    selectSession,
    createNewSession,
    removeSession,
    messages
  } = useAppStore();

  return (
    <aside className="panel flex h-full flex-col rounded-lg bg-[var(--color-panel)] p-3">
      <div className="mb-3 flex items-center justify-between border-b border-[var(--color-line)] pb-3">
        <div>
          <p className="console-label">Sessions</p>
          <h2 className="mt-1 text-sm font-semibold">Execution history</h2>
        </div>
        <button
          className="flex h-9 w-9 items-center justify-center rounded-md border border-[var(--color-line)] bg-[#05070a] text-[var(--color-green)] transition hover:border-[var(--color-green)]"
          onClick={() => void createNewSession()}
          type="button"
          title="New session"
        >
          <Plus size={18} />
        </button>
      </div>

      <div className="space-y-2 overflow-y-auto pr-1">
        {sessions.map((session) => (
          <div
            className={`rounded-md border px-3 py-2 transition ${
              session.id === currentSessionId
                ? "border-[rgba(84,244,166,0.5)] bg-[rgba(84,244,166,0.08)]"
                : "border-[var(--color-line)] bg-[#0a0d12] hover:border-[rgba(104,216,255,0.45)]"
            }`}
            key={session.id}
          >
            <button
              className="w-full text-left"
              onClick={() => void selectSession(session.id)}
              type="button"
            >
              <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <p className="truncate text-sm font-medium">{session.title}</p>
                  <p className="mt-1 font-mono text-[11px] text-[var(--color-ink-soft)]">
                    {session.message_count} message{session.message_count === 1 ? "" : "s"}
                  </p>
                </div>
                <MessageSquare className="mt-1 text-[var(--color-ink-soft)]" size={16} />
              </div>
            </button>
            <button
              className="mt-2 flex items-center gap-2 font-mono text-[11px] text-[var(--color-red)] opacity-75 transition hover:opacity-100"
              onClick={() => void removeSession(session.id)}
              type="button"
            >
              <Trash2 size={14} />
              Delete
            </button>
          </div>
        ))}
      </div>

      <div className="mt-3 flex min-h-0 flex-1 flex-col rounded-md border border-[var(--color-line)] bg-[#05070a] p-3">
        <p className="console-label">Raw Messages</p>
        <div className="mt-3 space-y-3 overflow-y-auto pr-1">
          {messages.map((message) => (
            <div
              className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] px-3 py-2"
              key={message.id}
            >
              <div className="mb-1 flex items-center justify-between font-mono text-[10px] uppercase text-[var(--color-ink-soft)]">
                <span>{message.role}</span>
                <span>{message.toolCalls.length} tools</span>
              </div>
              <p className="text-xs leading-5 text-[var(--color-ink-soft)]">{preview(message.content)}</p>
            </div>
          ))}
        </div>
      </div>
    </aside>
  );
}
