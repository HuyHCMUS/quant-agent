# {TITLE}

**Generated**: {DATE}
**Author**: Quant Research Agent
**Request**: {ORIGINAL_USER_REQUEST}

---

## Executive Summary

{Write 2-3 paragraphs summarizing key findings. Focus on actionable insights. Write in Vietnamese.}

---

## Methodology

### Data Sources

| Dataset | Symbol | Interval | Period | Rows | Source |
|---------|--------|----------|--------|------|--------|
| {dataset_id} | {SYMBOL} | {interval} | {start} - {end} | {rows} | {source} |

### Analysis Approach

{Describe the analysis method: algorithms, window sizes, metrics used.}

### Scripts Used

| Script | Path | Params |
|--------|------|--------|
| {script_name} | `scripts/{path}` | `--arg1 val1 --arg2 val2` |

---

## Results

### {Section 1: Primary Findings}

{Main results with tables and numbers. Embed chart image paths if available.}

### {Section 2: Secondary Findings}

{Additional patterns discovered.}

### {Section 3: Comparative Analysis (if applicable)}

{Cross-symbol, cross-timeframe comparisons.}

---

## Key Insights

1. {Insight 1 — actionable and specific}
2. {Insight 2}
3. {Insight 3}

---

## Limitations

- {Limitation 1: e.g. "Only 1m data used, intraday patterns may differ on other timeframes"}
- {Limitation 2}

---

## Reproducibility

```bash
# Step 1: Fetch data
venv\Scripts\activate && python scripts/collectors/binance_klines.py --symbols {SYMBOLS} --interval {INTERVAL} --days {DAYS} --output_dir data/raw/klines

# Step 2: Run analysis
python scripts/analysis/{SCRIPT}.py --data_file data/raw/klines/{DATA_FILE} --window_size {WINDOW} --output_dir data/processed/{OUTPUT_DIR}
```

**Environment:** Python {VERSION}, pandas {VERSION}, numpy {VERSION}
**Data files:** {list of input data file paths}
**Output files:** {list of output file paths}
