# PDF Reading Guide

Read this before processing any PDF.

## Goals

- Extract text or tables without dumping entire PDFs into context.
- Keep page-level evidence.
- Choose the simplest extraction method that works.

## Quick Decision Table

| Situation | Preferred Tool |
| --- | --- |
| Normal text PDF | `pdftotext` |
| Need page-level control | `pdfplumber` |
| Need metadata or page count | `pypdf` |
| Need tables | `pdfplumber.extract_table()` / `extract_tables()` |
| Scanned image PDF | OCR tool outside this skill, if available |

## Fast Text Extraction

Prefer extracting to a file, then searching that file:

```bash
pdftotext input.pdf output.txt
rg -n "keyword" output.txt
```

Do not stream a large extracted PDF directly into the conversation.

## Page-Level Text With pdfplumber

```python
import pdfplumber

path = "knowledge/example.pdf"
with pdfplumber.open(path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        text = page.extract_text() or ""
        if "keyword" in text:
            print("page", page_num)
            print(text[:1500])
```

## Table Extraction

```python
import pdfplumber

path = "knowledge/example.pdf"
with pdfplumber.open(path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        tables = page.extract_tables()
        for table in tables:
            if table:
                print("page", page_num)
                for row in table[:10]:
                    print(row)
```

## Metadata and Page Count

```python
from pypdf import PdfReader

reader = PdfReader("knowledge/example.pdf")
print(len(reader.pages))
print(reader.metadata)
```

## Retrieval Workflow

1. Select likely PDFs from `data_structure.md`, filenames, and the user's constraints.
2. Extract text to a sidecar file or inspect page-by-page.
3. Search the extracted text with `rg`.
4. Read local context around hits.
5. Cite the original PDF path and page number when possible.

## Practical Rules

- Keep extracted files under a temporary or clearly named location.
- Use exact keywords first, then synonyms.
- If text extraction is empty, the PDF may be scanned; state that OCR is required.
- For financial or tabular PDFs, verify table extraction before trusting column alignment.
- Never invent values from partially extracted tables.
