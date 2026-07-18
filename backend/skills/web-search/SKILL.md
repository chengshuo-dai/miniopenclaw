---
name: web_search
description: "Use Tavily to search current information, official documentation, news, market data, and external facts. Use when the user explicitly asks to search, browse, check official sites, provide links, verify facts, or when the task depends on current external information. Prefer the Tavily script in this skill directory instead of scraping search result pages."
---

## Goal

Use the Tavily Search API to return traceable web results and provide an answer with source links and time context.

## Requirements

- `TAVILY_API_KEY` must be set.
- Use this script by default:

```powershell
python skills/web-search/scripts/tavily_search.py --query "search terms"
```

- If `TAVILY_API_KEY` is missing, authentication fails, rate limits occur, or the API returns an error, state the failure clearly.
- Do not pretend the web search succeeded.
- Do not silently switch to another search engine.

## Query Strategy

1. Compress the user's question into one main query when possible, ideally under 400 characters.
2. Split complex questions into multiple focused subqueries instead of putting multiple topics into one long prompt.
3. Choose `topic` by scenario:
   - `general`: official sites, docs, stable facts, product information
   - `news`: latest updates, today, recent events
   - `finance`: gold prices, stocks, exchange rates, financial or market data
4. Use `search_depth=basic` by default. Use `advanced` only when higher relevance or finer evidence is needed.
5. For time-sensitive queries, add `--time-range day|week|month|year`.
6. For finance queries, rewrite the need into English tickers, market names, and units.
   - Less useful: `gold price today`
   - Better: `XAU USD price today`
   - Also useful: `spot gold price USD per ounce`
7. If a finance query returns no useful results, retry once with ticker-style wording.
8. For official information, prefer domain filters:
   - `--include-domain docs.langchain.com`
   - `--include-domain openai.com`
9. If the user needs verifiable sources, prefer high-scoring authoritative results. If necessary, use `fetch_url` on one or two Tavily result URLs.

## Recommended Commands

### Official Documentation

```powershell
python skills/web-search/scripts/tavily_search.py --query "LangChain create_agent" --topic general --include-domain docs.langchain.com --max-results 3
```

### Recent Updates

```powershell
python skills/web-search/scripts/tavily_search.py --query "OpenAI API latest updates" --topic news --time-range month --max-results 5
```

### Market Data

```powershell
python skills/web-search/scripts/tavily_search.py --query "XAU USD price today" --topic finance --time-range day --max-results 5
```

## Execution Steps

1. Decide whether the task truly needs web search and whether it is `general`, `news`, or `finance`.
2. Run the Tavily script and read the returned JSON.
3. Prioritize:
   - `results[].title`
   - `results[].url`
   - `results[].score`
   - `results[].published_date`
   - `results[].content`
4. If the results are clear enough, answer directly and cite sources.
5. If the question is high risk, detail-sensitive, or sources conflict:
   - Retry once with a more specific query.
   - Use `fetch_url` on candidate Tavily URLs to verify source text.
6. For "today", "latest", or "current" queries, include the search date or source publication date in the answer.

## Result Selection Rules

- Do not rely on only the first result.
- Prefer official docs, official announcements, governments, universities, standards bodies, and reputable primary reporting.
- If sources conflict, prefer the newest authoritative source and state the conflict.
- If Tavily returns aggregator pages, SEO pages, or low-quality reposts, retry with better query terms or domain filters.

## Failure Handling

1. If the script reports `TAVILY_API_KEY is not set`, say local configuration is missing.
2. If Tavily returns `401/403`, say authentication failed.
3. If Tavily returns `429`, say rate limits or quota were hit.
4. If Tavily returns `5xx` or a network error, say the Tavily service or network path failed.
5. If evidence is insufficient, say "This Tavily search did not provide enough evidence" and do not invent an answer.

## Output Format

Recommended shape:

```md
Conclusion: ...

Evidence:
1. ...
2. ...

Sources:
- Title 1: URL
- Title 2: URL

Time context:
- Search date: 2026-03-10
- Or source publication date: 2026-03-10
```

## Special Constraints

- Do not omit time context for information that clearly changes.
- Do not rely only on secondhand summaries for high-risk information.
- For live market data, prefer `topic=finance` and include the market or pricing unit.
