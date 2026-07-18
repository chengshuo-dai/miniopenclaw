"use client";

import { useState, useEffect } from "react";
import { createPortal } from "react-dom";
import { FileStack, Plus, Sparkles, SlidersHorizontal } from "lucide-react";

import { useAppStore } from "@/lib/store";
import { InspectorPanel } from "@/components/editor/InspectorPanel";

export function Navbar() {
  const [isInspectorOpen, setIsInspectorOpen] = useState(false);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  const {
    createNewSession,
    renameCurrentSession,
    sessions,
    currentSessionId
  } = useAppStore();

  const currentTitle =
    sessions.find((session) => session.id === currentSessionId)?.title ?? "New Session";

  return (
    <header className="panel flex h-[76px] items-center justify-between rounded-lg bg-[var(--color-panel)] px-4">
      <div className="flex min-w-0 items-center gap-4">
        <div className="flex h-11 w-11 items-center justify-center rounded-md border border-[var(--color-line)] bg-[#05070a] text-[var(--color-green)]">
          <Sparkles size={19} />
        </div>
        <div className="min-w-0">
          <p className="console-label">
            Mini-OpenClaw / local agent runtime
          </p>
          <div className="mt-1 flex min-w-0 items-center gap-3">
            <span className="h-2 w-2 rounded-full bg-[var(--color-green)] shadow-[0_0_16px_rgba(84,244,166,0.9)]" />
            <h1 className="truncate text-lg font-semibold">{currentTitle}</h1>
            <button
              className="hidden rounded border border-[var(--color-line)] px-2.5 py-1 font-mono text-xs text-[var(--color-ink-soft)] transition hover:border-[var(--color-ocean)] hover:text-[var(--color-ocean)] sm:block"
              onClick={() => {
                const next = window.prompt("Rename current session", currentTitle);
                if (next) {
                  void renameCurrentSession(next);
                }
              }}
              type="button"
            >
              Rename
            </button>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-2">
        <button
          className="flex h-9 items-center gap-2 rounded-md border border-[var(--color-line)] bg-[var(--color-panel-raised)] px-3 font-mono text-xs text-[var(--color-ink)] transition hover:border-[var(--color-green)] hover:text-[var(--color-green)]"
          onClick={() => void createNewSession()}
          type="button"
        >
          <Plus size={16} />
          New Session
        </button>
        <div className="hidden h-9 items-center gap-2 rounded-md border border-[rgba(255,180,84,0.28)] bg-[rgba(255,180,84,0.08)] px-3 font-mono text-xs text-[var(--color-ember)] lg:flex">
          <FileStack size={16} />
          File-first Memory
        </div>
        <button
          className="flex h-9 w-9 items-center justify-center rounded-md border border-[var(--color-line)] bg-[var(--color-panel-raised)] text-[var(--color-ink-soft)] transition hover:border-[var(--color-ocean)] hover:text-[var(--color-ocean)]"
          onClick={() => setIsInspectorOpen(true)}
          title="Open Inspector"
          type="button"
        >
          <SlidersHorizontal size={16} />
        </button>
      </div>

      {isInspectorOpen && mounted && createPortal(
        <div className="fixed inset-0 z-[9999] flex items-center justify-center">
          <div
            className="absolute inset-0 bg-black/70 backdrop-blur-sm"
            onClick={() => setIsInspectorOpen(false)}
          />
          <div className="relative z-10 flex h-[84vh] w-[92vw] max-w-5xl flex-col shadow-2xl">
            <InspectorPanel onClose={() => setIsInspectorOpen(false)} />
          </div>
        </div>,
        document.body
      )}
    </header>
  );
}
