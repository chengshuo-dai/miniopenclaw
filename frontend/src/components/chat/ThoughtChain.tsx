"use client";

import { TerminalSquare } from "lucide-react";

import type { ToolCall } from "@/lib/api";

export function ThoughtChain({ toolCalls }: { toolCalls: ToolCall[] }) {
  if (!toolCalls.length) {
    return null;
  }

  const toolNames = Array.from(new Set(toolCalls.map(tc => tc.tool))).join(", ");

  return (
    <details className="mb-3 rounded-md border border-[rgba(255,180,84,0.28)] bg-[rgba(255,180,84,0.07)] p-3">
      <summary className="flex cursor-pointer list-none items-center gap-2 font-mono text-xs font-medium text-[var(--color-ember)] outline-none">
        <TerminalSquare size={16} />
        <span>{toolCalls.length} tool call{toolCalls.length === 1 ? "" : "s"}</span>
        {toolNames && <span className="ml-1 text-[11px] font-normal opacity-70">({toolNames})</span>}
      </summary>
      <div className="mt-3 space-y-3">
        {toolCalls.map((toolCall, index) => (
          <div className="rounded-md border border-[var(--color-line)] bg-[#05070a] p-3" key={`${toolCall.tool}-${index}`}>
            <div className="mb-2 font-mono text-xs font-medium text-[var(--color-ink)]">
              {toolCall.tool}
            </div>
            <div className="space-y-2 text-xs">
              {toolCall.input && (
                <div className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] p-3">
                  <div className="mb-1 font-mono font-medium text-[var(--color-ocean)]">Input</div>
                  <pre className="mono whitespace-pre-wrap break-all">{toolCall.input}</pre>
                </div>
              )}
              {toolCall.output && (
                <div className="rounded-md border border-[var(--color-line)] bg-[var(--color-panel)] p-3">
                  <div className="mb-1 font-mono font-medium text-[var(--color-green)]">Output</div>
                  <div className="mono max-h-60 overflow-y-auto whitespace-pre-wrap break-all">{toolCall.output}</div>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>
    </details>
  );
}
