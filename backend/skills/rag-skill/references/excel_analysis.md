# Excel Analysis Guide

Read this after `excel_reading.md` and before analyzing Excel data.

## Quick Reference

| Task | Common Method | Example |
| --- | --- | --- |
| Filter rows | Boolean indexing | `df[df["sales"] > 10000]` |
| Group and aggregate | `groupby` | `df.groupby("region")["sales"].sum()` |
| Sort | `sort_values` | `df.sort_values("sales", ascending=False)` |
| Add calculated column | assignment | `df["profit"] = df["revenue"] - df["cost"]` |
| Summary stats | `describe` | `df.describe()` |

## Safe Analysis Pattern

```python
import pandas as pd

path = "knowledge/example.xlsx"
df = pd.read_excel(path, sheet_name="Orders")

print(df.columns.tolist())
print(df.dtypes)
print(df.head())
```

Then filter and aggregate only the relevant columns:

```python
filtered = df[df["region"].eq("East")]
summary = filtered.groupby("category")["sales"].sum().sort_values(ascending=False)
print(summary.head(10))
```

## Date Filtering

```python
df["date"] = pd.to_datetime(df["date"], errors="coerce")
mask = (df["date"] >= "2025-01-01") & (df["date"] < "2025-04-01")
q1 = df[mask]
```

## Text Matching

```python
matches = df[df["description"].astype(str).str.contains("refund", case=False, na=False)]
```

## Output Rules

- Report the workbook and sheet name.
- State filters and aggregation logic.
- Include only the rows or summary needed to answer the question.
- If data is missing or ambiguous, say so instead of guessing.
