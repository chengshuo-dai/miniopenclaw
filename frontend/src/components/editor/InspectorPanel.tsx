"use client";

import Editor from "@monaco-editor/react";
import { Save, X } from "lucide-react";

import { useAppStore } from "@/lib/store";

export function InspectorPanel({ onClose }: { onClose?: () => void }) {
  const {
    editableFiles,
    inspectorPath,
    inspectorContent,
    inspectorDirty,
    loadInspectorFile,
    updateInspectorContent,
    saveInspector
  } = useAppStore();

  return (
    <aside className="panel flex h-full flex-col rounded-lg bg-[var(--color-panel)] p-4">
      <div className="mb-4 flex items-center justify-between border-b border-[var(--color-line)] pb-3">
        <div>
          <p className="console-label">Inspector</p>
          <h2 className="mt-1 text-base font-semibold">Memory / Skills / Prompt</h2>
        </div>
        <div className="flex items-center gap-2">
          <button
            className="flex h-9 items-center gap-2 rounded-md border border-[rgba(84,244,166,0.38)] bg-[rgba(84,244,166,0.1)] px-3 font-mono text-xs text-[var(--color-green)] transition hover:bg-[rgba(84,244,166,0.16)]"
            onClick={() => void saveInspector()}
            type="button"
          >
            <Save size={16} />
            {inspectorDirty ? "Save changes" : "Synced"}
          </button>
          {onClose && (
            <button
              className="flex h-9 w-9 items-center justify-center rounded-md border border-[var(--color-line)] bg-[#05070a] text-[var(--color-ink-soft)] transition hover:border-[var(--color-red)] hover:text-[var(--color-red)]"
              onClick={onClose}
              type="button"
            >
              <X size={16} />
            </button>
          )}
        </div>
      </div>

      <div className="mb-4 flex max-h-24 flex-wrap gap-2 overflow-y-auto pr-1">
        {editableFiles.map((path) => (
          <button
            className={`rounded-md border px-2.5 py-1 font-mono text-[11px] transition ${
              path === inspectorPath
                ? "border-[var(--color-ocean)] bg-[rgba(104,216,255,0.12)] text-[var(--color-ocean)]"
                : "border-[var(--color-line)] bg-[#05070a] text-[var(--color-ink-soft)] hover:border-[rgba(104,216,255,0.45)]"
            }`}
            key={path}
            onClick={() => void loadInspectorFile(path)}
            type="button"
          >
            {path}
          </button>
        ))}
      </div>

      <div className="flex-1 overflow-hidden rounded-md border border-[var(--color-line)] bg-[#05070a]">
        <Editor
          defaultLanguage="markdown"
          height="100%"
          onChange={(value) => updateInspectorContent(value ?? "")}
          options={{
            fontFamily: "var(--font-mono)",
            fontSize: 13,
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            wordWrap: "on"
          }}
          path={inspectorPath}
          theme="vs-dark"
          value={inspectorContent}
        />
      </div>
    </aside>
  );
}
