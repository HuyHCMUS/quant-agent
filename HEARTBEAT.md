# Scheduled Tasks

State file: `memory/heartbeat-state.json`

If the state file doesn't exist, create it with `{}` and treat all tasks as "never run."

---

## Current Mode: No Automatic Jobs

There is currently no fixed workflow or recurring analysis, so **do not configure heartbeat to run any scripts automatically**.

- `data/`, `scripts/`, and `reports/` may be completely empty.
- When the user has not requested a specific analysis, heartbeat should simply respond with `HEARTBEAT_OK`.

Later, once a workflow is agreed (e.g., auto data-refresh, weekly analysis, repo-health, etc.), you should:

1. Update this file to define each scheduled task explicitly.
2. Reuse existing skills for each task (`data-collector`, `analysis-planner`, `script-runner`, `report-generator`, `git-manager`, ...).
3. Track run state in `memory/heartbeat-state.json`.

## Scheduling (OpenClaw heartbeat / cron-like)

OpenClaw can run **recurring tasks** via heartbeat (cron-like scheduling driven by this file).

Rules:
- **Never self-configure scheduling** without explicit user approval.
- If the user asks for continuous monitoring or recurring alerts, you must:
  - Explain that this requires a scheduled job
  - Propose a concrete schedule (interval) and what will happen each run
  - Ask the user to confirm before editing this file or starting any long-running monitor

When a schedule is approved, define tasks here with:
- **name**
- **schedule** (e.g., every 5 minutes)
- **inputs** (symbols, timeframe, thresholds)
- **actions** (which scripts run, where outputs/logs go)
- **alert policy** (dedup window, quiet hours)

---

## Heartbeat Decision Flow (Hiện tại)

```
Heartbeat trigger
    │
    ├─ Read HEARTBEAT.md (this file)
    ├─ Read memory/heartbeat-state.json (if missing, create with {})
    │
    └─ No scheduled tasks defined
        └─ HEARTBEAT_OK
```
