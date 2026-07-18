"use client";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import { RetrievalCard } from "@/components/chat/RetrievalCard";
import { ThoughtChain } from "@/components/chat/ThoughtChain";
import type { RetrievalResult, ToolCall } from "@/lib/api";

export function ChatMessage({
  role,
  content,
  toolCalls,
  retrievals
}: {
  role: "user" | "assistant";
  content: string;
  toolCalls: ToolCall[];
  retrievals: RetrievalResult[];
}) {
  const isUser = role === "user";

  return (
    <article
      className={`max-w-[92%] rounded-lg border px-4 py-3 ${
        isUser
          ? "ml-auto border-[rgba(104,216,255,0.42)] bg-[rgba(104,216,255,0.08)] text-[var(--color-ink)]"
          : "mr-auto border-[var(--color-line)] bg-[#0a0d12] text-[var(--color-ink)]"
      }`}
    >
      <div className="mb-2 flex items-center gap-2 font-mono text-[10px] uppercase text-[var(--color-ink-soft)]">
        <span className={`h-1.5 w-1.5 rounded-full ${isUser ? "bg-[var(--color-ocean)]" : "bg-[var(--color-green)]"}`} />
        <span>{isUser ? "user input" : "agent output"}</span>
      </div>
      {!isUser && <RetrievalCard results={retrievals} />}
      {!isUser && <ThoughtChain toolCalls={toolCalls} />}
      {(!isUser && toolCalls.length > 0 && (!content || content.trim() === "") && !toolCalls.some(tc => tc.output === content)) ? null : (
        (content && content.trim() !== "" && (!toolCalls.length || !toolCalls.some(tc => tc.output.trim() === content.trim()))) && (
          <div className={isUser ? "whitespace-pre-wrap text-sm leading-7" : "markdown"}>
            {isUser ? (
              content
            ) : (
              <ReactMarkdown remarkPlugins={[remarkGfm]}>
                {content}
              </ReactMarkdown>
            )}
          </div>
        )
      )}
      {!isUser && (!content || content.trim() === "") && !toolCalls.length && (
        <div className="font-mono text-sm text-[var(--color-green)]">Thinking...</div>
      )}
    </article>
  );
}
