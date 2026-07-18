"use client";

import { useEffect, useRef } from "react";

import { ChatInput } from "@/components/chat/ChatInput";
import { ChatMessage } from "@/components/chat/ChatMessage";
import { useAppStore } from "@/lib/store";

export function ChatPanel() {
  const { messages, sendMessage, isStreaming, tokenStats } = useAppStore();
  const endRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <section className="flex h-full min-w-0 flex-1 flex-col gap-3">
      <div className="panel flex h-[64px] items-center justify-between rounded-lg bg-[var(--color-panel)] px-4">
        <div>
          <p className="console-label">Conversation</p>
          <h2 className="mt-1 text-sm font-semibold">Live execution stream</h2>
        </div>
        <div className="rounded-md border border-[var(--color-line)] bg-[#05070a] px-3 py-1.5 font-mono text-xs text-[var(--color-green)]">
          {tokenStats ? `${tokenStats.total_tokens} tokens` : "No metrics yet"}
        </div>
      </div>

      <div className="panel flex min-h-0 flex-1 flex-col rounded-lg bg-[var(--color-panel)] p-3">
        <div className="flex-1 space-y-3 overflow-y-auto pr-2">
          {!messages.length && (
            <div className="rounded-lg border border-dashed border-[rgba(104,216,255,0.35)] bg-[#05070a] p-6">
              <p className="console-label">Ready</p>
              <h3 className="mt-3 max-w-3xl text-2xl font-semibold">
                Local agent lab. Inspect every prompt, tool call, and memory hit.
              </h3>
              <p className="mt-3 max-w-2xl text-sm leading-6 text-[var(--color-ink-soft)]">
                Ask directly, or edit Memory, Skills, and Workspace files in the Inspector.
                System prompts, sessions, and tool execution stay traceable.
              </p>
              <div className="mt-5 grid gap-2 font-mono text-xs text-[var(--color-ink-soft)] sm:grid-cols-3">
                <div className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] p-3">
                  <span className="text-[var(--color-green)]">01</span> Stream responses
                </div>
                <div className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] p-3">
                  <span className="text-[var(--color-ocean)]">02</span> Replay tools
                </div>
                <div className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] p-3">
                  <span className="text-[var(--color-ember)]">03</span> Audit memory
                </div>
              </div>
            </div>
          )}

          {messages.map((message) => (
            <ChatMessage
              content={message.content}
              key={message.id}
              retrievals={message.retrievals}
              role={message.role}
              toolCalls={message.toolCalls}
            />
          ))}
          <div ref={endRef} />
        </div>
      </div>

      <ChatInput disabled={isStreaming} onSend={sendMessage} />
    </section>
  );
}
