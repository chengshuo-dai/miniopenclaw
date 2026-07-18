---
name: kb-retriever
description: "Retrieval and Q&A helper for local knowledge directories. Core flow: navigate layered directory indexes, read PDF/Excel reference guides before processing those files, then perform progressive retrieval with grep, Read, pdfplumber, and pandas without loading entire large files."
---

# Local Knowledge Base Retrieval Skill

## Knowledge Directory Model

The knowledge base is a local directory containing multiple file types such as `.md`, `.txt`, `.pdf`, `.xlsx`, and `.json`. It is usually organized by domain or business purpose.

Use layered directory indexes:

- The root directory may contain `data_structure.md` describing major domain folders.
- Each domain folder may contain its own `data_structure.md`.
- Deeper folders may repeat this pattern.

Default root:

- Use `knowledge/` under the current backend/project directory unless the user explicitly provides another path.
- If the default root is missing, ask the user for the correct path instead of guessing.

## Mandatory Rule: Learn Before Processing

When a candidate file is PDF or Excel, read the relevant reference before processing:

- PDF: `skills/rag-skill/references/pdf_reading.md`
- Excel reading: `skills/rag-skill/references/excel_reading.md`
- Excel analysis: `skills/rag-skill/references/excel_analysis.md`

Do not process raw PDF or Excel files before reading these guides.

## Overall Workflow

1. Understand the user request.
   Extract subject keywords, time/version constraints, desired output type, and whether the user specified a knowledge root.

2. Confirm the knowledge root.
   Prefer the user-specified path. Otherwise check `knowledge/` with `test -d knowledge`.

3. Traverse `data_structure.md` indexes.
   Read index files in the current directory and select the most relevant subdirectories or files. Recurse only into promising branches.

4. Build a candidate file list.
   Prefer files whose names, folders, or index descriptions match the user question.

5. Process files by type.
   Use text search for text files, reference-guided extraction for PDFs, pandas-guided inspection for Excel, and structured field search for JSON.

6. Iterate.
   Search with 3-8 focused keywords, inspect local context around hits, refine terms, and stop after at most 5 useful retrieval rounds.

7. Answer with evidence.
   Give the conclusion first, then cite the most relevant files and approximate locations.

## Common Retrieval Principles

- Never load a large file from beginning to end unless it is confirmed small.
- Prefer `rg` or grep-style search to locate candidate lines before reading context.
- Read local windows around hits, such as nearby lines or neighboring pages.
- Preserve source information: file path, page number, sheet name, row index, or record ID.
- If no direct hit exists, say that clearly and provide the closest evidence.

## Text and Markdown Strategy

1. Select likely `.md` and `.txt` files from directory indexes and filenames.
2. Search for exact terms first, then synonyms and related terms.
3. Read nearby sections around matches.
4. Keep file path and heading/line context for the final answer.

## PDF Strategy

1. Read `references/pdf_reading.md` before processing any PDF.
2. Select 1-3 likely PDFs based on `data_structure.md`, filename, and user constraints.
3. Prefer extracting text to a file with `pdftotext input.pdf output.txt` or using `pdfplumber`.
4. Search the extracted text with grep/rg instead of dumping it into context.
5. For tables, use `pdfplumber` table extraction and cite page numbers when possible.

## Excel Strategy

1. Read `references/excel_reading.md` and `references/excel_analysis.md` before processing Excel.
2. Inspect workbook sheet names and a small preview with pandas.
3. Identify relevant columns, types, dates, and key fields.
4. Use pandas filters, groupby, sorting, and aggregation.
5. Avoid loading more rows/columns than needed. Use `nrows`, `usecols`, and chunked logic when possible.
6. Cite workbook, sheet, and row or filter criteria.

## JSON Strategy

1. Determine whether the root is an object or array before reading deeply.
2. Preview only a few records.
3. Identify fields such as `question`, `answer`, `label`, `url`, IDs, and nested objects.
4. Prefer field-level filtering over full-text scanning.
5. For FAQ-style JSON, search `label` and `question` first, then `answer`.
6. Return only necessary fields and cite record index or ID when available.

## Tool Coordination

- Use `grep`/`rg` for keyword location.
- Use `read_file` only for local, bounded file reads.
- Use `python_repl` for pandas, pdfplumber, JSON parsing, or short extraction scripts.
- Use `terminal` for shell utilities such as `find`, `rg`, `pdftotext`, or `file`.

## Answer Style

- Answer in the user's language.
- Start with the conclusion.
- Provide concise supporting evidence.
- Include source references such as:
  - `Source: design/api_gateway.md near line 100`
  - `Source: reports/2023_Q1_sales.xlsx, Summary sheet`
  - `Source: manual.pdf page 12`
- Do not fabricate facts when the current knowledge base lacks evidence.
- If information is partial, say what was found and what remains missing.
