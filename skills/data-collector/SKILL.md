---
name: data-collector
description: Fetch or prepare market data using collector scripts. Use when the user needs historical price data, klines, OHLCV data, or when data/catalog.json shows missing datasets for an analysis.
---

# Data Collector

Collect historical market data (for example from Binance) and store it as CSV files.

**Called from:** AGENTS.md Step 3 (DATA)
**Calls:** script-runner skill (if no collector script exists)

## Before Fetching

**Always check existing data first:**
1. Read `data/catalog.json` to see what's already available
2. If the required symbol, interval, and date range already exist → skip fetch
3. Only fetch what's missing

## Fetching Data

1. Read `scripts/registry.json` → find a script with category `collectors` and matching tags
2. Read that script's `inputs` for the required parameters
3. Activate venv and run:
   ```bash
   venv\Scripts\activate && python scripts/<path from registry> --symbols <SYMBOL> --interval <interval> --days <days> --output_dir data/raw/klines
   ```

**If no collector script exists in the registry:**
- Use the **script-runner** skill to create one
- Follow the script-runner's "Creating a New Script" procedure
- Register it in `scripts/registry.json` before continuing

## After Fetching

**Always update `data/catalog.json`** — add to the `"datasets"` array:

```json
{
  "id": "<SYMBOL>_<interval>_<days>d",
  "name": "<SYMBOL> <interval> Klines <days>d",
  "path": "data/raw/klines/<SYMBOL>_<interval>_<days>d.csv",
  "source": "binance",
  "symbol": "<SYMBOL>",
  "interval": "<interval>",
  "days": <days>,
  "rows": <row_count from script output>,
  "collected_at": "<ISO timestamp>"
}
```

Note: the `path` field is **relative to the workspace root** (e.g., `data/raw/klines/BTCUSDT_1m_90d.csv`).

When analysis scripts produce processed output files, add entries to the `"processed"` array with the same format (adjusting path and description accordingly).

## Tracked Symbols

See `config/symbols.json` for the list of tracked symbols and their priorities.

## Error Handling

- **API rate limit**: Collector scripts have built-in sleep between requests. If still hitting limits, reduce date range or fetch symbols one at a time.
- **Timeout**: For large date ranges (>180 days), split into multiple smaller fetches (e.g., 90 days each).
- **No data returned**: Verify the symbol exists on Binance. Check for typos.
- **Network error**: Retry up to 3 times with backoff (0s → 5s → 30s). See AGENTS.md Error Recovery for general guidance.
