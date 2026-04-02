# Available Tools & Environment

All tasks are performed using OpenClaw's built-in tools. Custom skills (in `skills/`) provide detailed instructions for each capability — read the relevant `SKILL.md` for step-by-step guidance.

## Built-in Tools

These are the tool names used in OpenClaw. If running in a different environment (e.g., Cursor), map them to equivalent tools (Shell for exec, Read for read_file, Write for write_file, etc.).

| Tool | Description |
|------|-------------|
| `exec` / `bash` | Run shell commands (Python scripts, git, file ops) |
| `read_file` | Read file contents (CSV, JSON, Python, Markdown) |
| `write_file` | Write file contents (reports, configs, scripts) |
| `list_directory` | List files in a directory |
| `http_request` | Call HTTP APIs directly |
| `search_web` | Search the web for information |

## Python Environment

| Item | Value |
|------|-------|
| Python | 3.10+ |
| Virtual env | `venv/` at workspace root |
| Activate (Windows) | `venv\Scripts\activate` |
| Activate (Linux/Mac) | `source venv/bin/activate` |
| Dependencies | `pip install -r requirements.txt` |

**Activation shorthand:** Throughout all instructions, "activate venv" means run the appropriate command for your OS. Default is Windows.

### Installed Libraries

| Library | Purpose |
|---------|---------|
| `pandas` >= 2.0 | DataFrame operations, time series |
| `numpy` >= 1.24 | Numerical computing |
| `matplotlib` >= 3.7 | Charts/visualizations |
| `seaborn` >= 0.12 | Statistical visualizations |
| `scipy` >= 1.10 | Statistical tests, correlations |
| `requests` >= 2.28 | HTTP requests |
| `python-dateutil` >= 2.8 | Date parsing |
| `tqdm` >= 4.65 | Progress bars |

## Directory Layout

```
quant-research-agent/          (workspace root)
├── AGENTS.md                  # Operating contract (READ FIRST)
├── SOUL.md                    # Persona, values, identity
├── TOOLS.md                   # This file — tools & environment
├── SKILLS.md                  # Installed skills overview
├── HEARTBEAT.md               # Scheduled tasks
├── IDENTITY.md                # Name/avatar/vibe
├── USER.md                    # About the user
├── MEMORY.md                  # Long-term curated memory
│
├── skills/                    # Custom skills (SKILL.md each, fixed set)
│   ├── analysis-planner/
│   ├── data-collector/
│   ├── script-runner/
│   ├── report-generator/
│   └── git-manager/
│
├── scripts/
│   ├── registry.json          # Script catalog (source of truth, may be empty at the beginning)
│   ├── analysis/              # Analysis scripts (can be empty)
│   ├── collectors/            # Data collection scripts (can be empty)
│   └── utils/                 # Utility scripts (can be empty)
│
├── data/
│   ├── catalog.json           # Data catalog (source of truth, starts empty)
│   ├── raw/klines/            # Raw OHLCV CSVs (only created when a specific analysis needs them)
│   └── processed/flip_counts/ # Processed analysis results (only created when there are corresponding analysis scripts)
│
├── reports/
│   ├── index.json             # Report index (source of truth)
│   ├── daily/
│   ├── weekly/
│   └── analysis/
│
├── templates/                 # Report templates
├── config/
│   ├── symbols.json           # Tracked symbols + priorities
│   └── analysis_presets.json  # Predefined analysis configs
├── logs/                      # Execution logs
├── memory/                    # Daily notes, heartbeat state
│   └── heartbeat-state.json
├── venv/                      # Python virtual environment
└── requirements.txt
```

## Critical Registry Files

These 3 JSON files are the agent's "lookup memory" — read them before every analysis task:

| File | What it contains | When to update |
|------|------------------|----------------|
| `scripts/registry.json` | All scripts with metadata, params, outputs | After creating/modifying a script |
| `data/catalog.json` | All datasets with paths, date ranges, row counts | After fetching/processing data |
| `reports/index.json` | All reports with metadata, linked datasets/scripts | After generating a report |

## Data File Formats

### Raw Klines CSV (from a collector script)
```
open_time, open, high, low, close, volume, close_time, quote_volume, num_trades, taker_buy_volume, taker_buy_quote_volume, ignore
```

### Flip Counts CSV (from a flip analysis script)
```
window, flip_count, quote_volume, num_trades, hour, weekday
```

## Naming Conventions

| Type | Pattern | Example |
|------|---------|---------|
| Scripts | `snake_case.py` | `flip_analysis.py` |
| Raw data | `{SYMBOL}_{interval}_{period}.csv` | `BTCUSDT_1m_90d.csv` |
| Processed data | `{SYMBOL}_{analysis}_{period}.csv` | `BTCUSDT_flip_15m_90d.csv` |
| Daily reports | `YYYY-MM-DD.md` | `2024-01-15.md` |
| Weekly reports | `YYYY-WNN.md` | `2024-W03.md` |
| Analysis reports | `{analysis}_{subject}_{date}.md` | `flip_analysis_btc_q1_2024.md` |
| Git commits | `<type>: <description>` | `feat: add flip analysis script` |

### Git Commit Types
`feat:`, `fix:`, `data:`, `report:`, `chore:`, `refactor:`
