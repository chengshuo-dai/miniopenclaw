# Excel Reading Guide

Read this before processing any Excel workbook.

## Goals

- Identify workbook structure without loading unnecessary data.
- Read only the sheets, columns, and rows needed for the user's question.
- Preserve source context such as workbook path, sheet name, column names, and row indexes.

## Quick Inspection

```python
import pandas as pd

path = "knowledge/example.xlsx"
xls = pd.ExcelFile(path)
print(xls.sheet_names)

for sheet in xls.sheet_names:
    preview = pd.read_excel(path, sheet_name=sheet, nrows=5)
    print(sheet)
    print(preview.head())
    print(preview.dtypes)
```

## Reading Patterns

Read one sheet:

```python
df = pd.read_excel(path, sheet_name="Summary")
```

Read a preview only:

```python
df = pd.read_excel(path, sheet_name="Summary", nrows=50)
```

Read selected columns:

```python
df = pd.read_excel(path, sheet_name="Orders", usecols=["order_id", "customer", "amount"])
```

Handle header offsets:

```python
df = pd.read_excel(path, sheet_name="Report", header=2)
```

## Practical Rules

- Inspect sheet names first.
- Preview 5-50 rows before loading a full sheet.
- Check `df.columns`, `df.dtypes`, and null counts.
- Normalize column names only after recording the original names.
- If a workbook is large, restrict with `usecols`, `nrows`, or filters after preview.
- Keep evidence: file path, sheet name, columns used, and filter conditions.

## Common Problems

- Merged cells may create unnamed columns. Inspect the preview and header row.
- Dates may load as strings. Use `pd.to_datetime(..., errors="coerce")`.
- Numbers may include commas or currency symbols. Clean only the target columns.
- Empty rows or footers may need `skiprows` or `skipfooter`.
