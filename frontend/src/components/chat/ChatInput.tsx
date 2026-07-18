"use client";

import { SendHorizonal } from "lucide-react";
import { useState } from "react";

export function ChatInput({
  disabled,
  onSend
}: {
  disabled: boolean;
  onSend: (value: string) => Promise<void>;
}) {
  const [value, setValue] = useState("");

  return (
    <div className="panel rounded-lg bg-[var(--color-panel)] p-3">
      <textarea
        className="min-h-24 w-full resize-none rounded-md border border-[var(--color-line)] bg-[#05070a] px-4 py-3 font-mono text-sm text-[var(--color-ink)] outline-none placeholder:text-[var(--color-ink-soft)]"
        onChange={(event) => setValue(event.target.value)}
        onKeyDown={(event) => {
          if ((event.metaKey || event.ctrlKey) && event.key === "Enter") {
            event.preventDefault();
            const nextValue = value.trim();
            if (!nextValue) {
              return;
            }
            void onSend(nextValue);
            setValue("");
          }
        }}
        placeholder="Enter your question. Cmd/Ctrl + Enter to send."
        value={value}
      />
      <div className="mt-3 flex items-center justify-between gap-3">
        <p className="font-mono text-xs text-[var(--color-ink-soft)]">
          Cmd/Ctrl + Enter dispatches to the agent runtime.
        </p>
        <button
          className="flex h-9 items-center gap-2 rounded-md bg-[var(--color-green)] px-4 font-mono text-xs font-semibold text-[#061008] transition hover:brightness-110 disabled:cursor-not-allowed disabled:bg-[rgba(84,244,166,0.28)] disabled:text-[rgba(216,226,236,0.45)]"
          disabled={disabled || !value.trim()}
          onClick={() => {
            const nextValue = value.trim();
            if (!nextValue) {
              return;
            }
            void onSend(nextValue);
            setValue("");
          }}
          type="button"
        >
          <SendHorizonal size={16} />
          Send
        </button>
      </div>
    </div>
  );
}
