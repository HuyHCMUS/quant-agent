# Installed Skills

Skills provide modular instructions for specific capabilities. OpenClaw discovers them from the `skills/` directory and makes them available in every session.

Each skill has a `SKILL.md` with detailed instructions on when and how to perform tasks using built-in tools (exec, file operations, etc.).

## Available Skills

| Skill | Directory | Description |
|-------|-----------|-------------|
| **analysis-planner** | `skills/analysis-planner/` | Turn vague research questions into concrete analysis plans (data, scripts, outputs) |
| **data-collector** | `skills/data-collector/` | Fetch/prepare market data using collector scripts |
| **script-runner** | `skills/script-runner/` | Run, list, and manage Python analysis scripts |
| **report-generator** | `skills/report-generator/` | Generate analysis reports in Markdown |
| **git-manager** | `skills/git-manager/` | Manage Git repository (commit, push, sync) |

## How Skills Work

1. OpenClaw loads skills from `skills/` at session start
2. Each skill's name and description appear in the system prompt
3. When a task matches a skill, **read that skill's `SKILL.md`** for detailed instructions
4. Execute using built-in tools (`exec` for Python scripts, `read_file`/`write_file` for data)

**Current default state:**  
- The skills above are **fixed** and always available.  
- `scripts/` may be completely empty (no scripts).  
- When starting a concrete problem (e.g., flip analysis, correlation, volume, etc.), use `analysis-planner` to design the workflow, then use `script-runner` + other skills to create scripts and update `scripts/registry.json`.

## Scheduling Note

Recurring workflows (monitoring, periodic refresh, recurring alerts) are configured via `HEARTBEAT.md` (OpenClaw heartbeat / cron-like scheduling).

Rule:
- The agent must **propose and ask for confirmation** before creating or changing any scheduled tasks.

## Skill Dependency Graph

```
AGENTS.md workflow
    │
    ├─ Step 2 (PLAN) → analysis-planner
    │
    ├─ Step 3 (DATA) → data-collector
    │                     └─ calls script-runner (if no collector exists)
    │
    ├─ Step 4 (EXECUTE) → script-runner
    │
    ├─ Step 6 (REPORT) → report-generator
    │                       └─ calls git-manager (to commit)
    │
    └─ After session → git-manager
```

## Critical Files (read before every analysis task)

| File | Purpose |
|------|---------|
| `scripts/registry.json` | All available scripts + metadata |
| `data/catalog.json` | All available datasets + metadata |
| `config/analysis_presets.json` | Predefined analysis configurations |
| `reports/index.json` | All generated reports |
