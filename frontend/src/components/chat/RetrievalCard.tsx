"use client";

import { Database } from "lucide-react";

import type { RetrievalResult } from "@/lib/api";

export function RetrievalCard({ results }: { results: RetrievalResult[] }) {
  if (!results.length) {
    return null;
  }

  return (
    <details className="mb-3 rounded-md border border-[rgba(104,216,255,0.3)] bg-[rgba(104,216,255,0.07)] p-3">
      <summary className="flex cursor-pointer list-none items-center gap-2 font-mono text-xs font-medium text-[var(--color-ocean)]">
        <Database size={16} />
        Retrieved {results.length} memory snippet{results.length === 1 ? "" : "s"}
      </summary>
      <div className="mt-3 space-y-3">
        {results.map((item, index) => (
          <div className="rounded-md border border-[var(--color-line)] bg-[#05070a] p-3" key={`${item.source}-${index}`}>
            <div className="mb-1 flex items-center justify-between gap-3 font-mono text-[11px] text-[var(--color-ink-soft)]">
              <span>{item.source}</span>
              <span className="text-[var(--color-green)]">{item.score.toFixed(3)}</span>
            </div>
            <p className="text-sm leading-6 text-[var(--color-ink)]">{item.text}</p>
          </div>
        ))}
      </div>
    </details>
  );
}
