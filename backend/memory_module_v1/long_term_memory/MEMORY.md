# Long-term Memory

## Project Context

## Lessons Learned

### 2026-03-10: Network Request Tool Reliability

- Problem: `fetch_url` and `terminal curl` repeatedly timed out or failed in the current environment.
- Working approach: `python_repl` with the `requests` library is the most reliable network-request path.
- Next-time note: for network-request tasks, prefer `python_repl` + `requests` with a 10-15 second timeout.

### 2026-03-10: Weather API Selection

- Problem: wttr.in was unstable and timed out multiple times.
- Working approach: Open-Meteo responds faster and more reliably.
- Next-time note: use Open-Meteo first for weather queries. Provide latitude and longitude coordinates.

## User Preferences

- The user wants the agent to try multiple approaches after failures instead of giving up too early.
- The user wants the agent to summarize lessons learned and avoid repeating the same failure.

## User Information

- Name: Lucas
- Dream Jobs: Applied AI Engineer
