# {TITLE} - Detailed Analysis

**Generated**: {DATE}
**Author**: Quant Research Agent
**Request**: {ORIGINAL_USER_REQUEST}
**Type**: Detailed Analysis Report

---

## 1. Executive Summary

{2-3 paragraphs summarizing findings. Reading this section alone should convey the key takeaways. Write in Vietnamese.}

---

## 2. Background & Objectives

### 2.1 Context
{Why was this analysis performed? Relevant market conditions or prior findings?}

### 2.2 Objectives
- {Objective 1}
- {Objective 2}
- {Objective 3}

### 2.3 Scope
| Item | Value |
|------|-------|
| Symbols | {list} |
| Period | {start} — {end} |
| Data interval | {interval} |
| Analysis window | {window_size} |

---

## 3. Methodology

### 3.1 Data Collection
{Data sources, collection method, data quality notes.}

### 3.2 Data Preprocessing
{Cleaning steps, transformations, derived features.}

### 3.3 Analysis Methods
{Algorithms, statistical tests, parameters used. Explain WHY each method was chosen.}

### 3.4 Tools & Scripts

| Step | Script | Command |
|------|--------|---------|
| Data collection | `binance_klines.py` | `python scripts/collectors/binance_klines.py --symbols ... --interval ... --days ... --output_dir ...` |
| Analysis | `{script}.py` | `python scripts/analysis/{script}.py --data_file ... --output_dir ...` |

---

## 4. Data Overview

### 4.1 Summary Statistics

| Metric | {SYMBOL_1} | {SYMBOL_2} |
|--------|-----------|-----------|
| Total candles | {n} | {n} |
| Date range | {start} - {end} | {start} - {end} |
| Mean close | {val} | {val} |
| Volatility (std) | {val} | {val} |

### 4.2 Data Quality

| Check | Status |
|-------|--------|
| Missing values | {count} |
| Duplicate timestamps | {count} |
| Time gaps | {count} |
| Outliers detected | {count} |

---

## 5. Results

### 5.1 {Primary Analysis}

{Detailed results with tables, charts, statistical tests.}

#### Statistical Summary
| Metric | Value |
|--------|-------|
| Mean | {val} |
| Median | {val} |
| Std Dev | {val} |
| Min / Max | {val} / {val} |
| Q25 / Q75 | {val} / {val} |

### 5.2 {Time-based Patterns}

{Patterns by hour, day, week.}

### 5.3 {Correlations}

{Correlations with other metrics.}

### 5.4 {Comparative Analysis}

{Comparisons across symbols, periods.}

---

## 6. Key Insights & Interpretation

1. **{Insight 1}**: {Detailed explanation + supporting evidence}
2. **{Insight 2}**: {Detailed explanation + supporting evidence}
3. **{Insight 3}**: {Detailed explanation + supporting evidence}

---

## 7. Limitations & Caveats

- {Limitation 1}
- {Limitation 2}
- {Potential biases or data quality issues}

---

## 8. Suggestions for Further Research

- {Suggestion 1: e.g. "Extend analysis to 4h windows"}
- {Suggestion 2: e.g. "Include funding rate correlation"}
- {Suggestion 3}

---

## Appendix

### A. Data Files

| File | Path | Rows | Size |
|------|------|------|------|
| {name} | `{path}` | {rows} | {size_mb} MB |

### B. Output Files

| File | Path | Description |
|------|------|-------------|
| {name} | `{path}` | {description} |

### C. Reproducibility

```bash
# Full reproduction steps:

# 1. Setup environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 2. Fetch data
python scripts/collectors/binance_klines.py \
  --symbols {SYMBOLS} --interval {INTERVAL} --days {DAYS} \
  --output_dir data/raw/klines

# 3. Run analysis
python scripts/analysis/{SCRIPT}.py \
  --data_file {DATA_FILE} \
  --window_size {WINDOW_SIZE} \
  --output_dir {OUTPUT_DIR}
```

**Environment:**
- Python: {version}
- pandas: {version}
- numpy: {version}
- scipy: {version}
