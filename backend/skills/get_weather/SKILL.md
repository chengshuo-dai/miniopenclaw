---
name: weather_lookup
description: "Look up weather for a specified city and summarize it in a concise user-ready response."
---

## Lessons Learned

[Important] The wttr.in API may be unstable or unreachable. It failed repeatedly on 2026-03-10.
Prefer Open-Meteo because it has been more stable and reliable.

[2026-03-10] When `fetch_url` or `terminal curl` times out or fails, switch to `python_repl` with the `requests` library. Do not repeatedly retry the same failing path.

## Execution Steps

### Option 1, Preferred: Open-Meteo API + python_repl

Use `python_repl`:

```python
import requests

# Beijing coordinates
lat, lon = 39.9042, 116.4074
url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
resp = requests.get(url, timeout=10)
data = resp.json()
```

### Option 2, Fallback: wttr.in + python_repl

```python
import requests

url = "https://wttr.in/Beijing?format=j1"
resp = requests.get(url, timeout=10)
data = resp.json()
```

### Option 3, Last Resort: fetch_url or terminal curl

Use this only if both Python-based approaches fail. Success is less likely.

## Troubleshooting

If any of these happen:

- `fetch_url` returns "Fetch failed" or times out.
- `terminal curl` hangs for more than 30 seconds.
- `urllib.request` times out.

Immediately switch to `python_repl` + `requests` and set a reasonable timeout, usually 10-15 seconds.

## Response Format

Answer in the user's language. Include:

- Temperature
- Weather condition, translating weather codes into readable text
- Wind speed
- Data source and timestamp

## Open-Meteo WMO Weather Codes

- 0: clear
- 1-3: mainly clear, partly cloudy, overcast
- 45-48: fog
- 51-67: drizzle or rain
- 71-77: snow
- 80-82: rain showers
- 95-99: thunderstorm
