---
name: git-manager
description: Manage the Git repository. Use when changes need to be committed, pushed, or synced. Also covers repo status checks and branch management.
---

# Git Manager

Manage version control for the workspace repository.

**Called from:** AGENTS.md (after reports, after sessions), other skills (after creating scripts/reports)

## First: Ensure Git is Initialized

Before any Git operation, check if this is a Git repo:

```bash
git status
```

If you get `fatal: not a git repository`:
1. Run `git init`
2. Create `.gitignore` if it doesn't exist (see template below)
3. For this internal, trusted repo:
   - You may **auto-create** the initial commit `chore: initial workspace setup` after initializing.
   - If a remote URL is already provided or configured, you may also push this initial commit (non-force).

### `.gitignore` Template

```
# Python
__pycache__/
*.py[cod]
venv/
.env

# Data (large raw files — use Git LFS if needed)
data/raw/**/*.csv
!data/raw/.gitkeep

# Logs
logs/*.log

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# OpenClaw internal
.openclaw/
```

## Check Status

```bash
git status
```

Shows: current branch, uncommitted changes, ahead/behind remote.

## Commit Changes

Always use conventional commit messages:

```bash
git add <files>
git commit -m "<type>: <description>"
```

### Commit Types

| Type | When |
|------|------|
| `feat` | New script or capability added |
| `fix` | Bug fix in existing script |
| `data` | Data collection or catalog update |
| `report` | New or updated analysis report |
| `chore` | Dependencies, config, maintenance |
| `refactor` | Code restructuring without behavior change |

### Examples

```bash
git add scripts/analysis/flip_analysis.py scripts/registry.json
git commit -m "feat: add flip analysis script"

git add reports/analysis/flip_btc_q1_2024.md reports/index.json
git commit -m "report: add BTC flip analysis Q1 2024"

git add data/catalog.json
git commit -m "data: update catalog with BTCUSDT 1m 90d"
```

### Auto-commit / auto-push policy (trusted internal repo)

For this internal agent:
- You may **auto-commit** changes that fall into these categories:
  - New or updated scripts under `scripts/` (analysis, collectors, utils)
  - Updates to `scripts/registry.json`, `data/catalog.json`, `reports/index.json`
  - New or updated Markdown reports under `reports/`
- You may **auto-push** these commits to the current branch, assuming:
  - A remote is already configured
  - This is a normal (non-force) push
- For other kinds of changes (e.g., config, dependencies, refactors), it is recommended to at least summarize and (optionally) ask before committing.

## Push Changes

```bash
git push origin main
```

Push after:
- New scripts are committed
- Reports are generated
- End of a work session with changes

Rules:
- For this internal trusted repo, pushes for the categories listed above may be done automatically.
- If no remote is configured, skip push and inform the user.

## Pull Latest

```bash
git pull origin main
```

Pull at:
- Start of a new session
- Before making changes if remote may have updates

If no remote is configured, skip pull.

## Branch Workflow

For larger changes, use feature branches:

```bash
git checkout -b feature/<name>
# ... make changes ...
git add .
git commit -m "feat: <description>"
git push origin feature/<name>
# merge when ready
git checkout main
git merge feature/<name>
git push origin main
```

### Branch Naming

| Pattern | Use |
|---------|-----|
| `feature/<name>` | New analysis scripts |
| `data/update-<date>` | Data collection updates |
| `report/<name>` | Report generation |

## Important Rules

- **DO NOT** commit large raw CSV files (>50MB) unless explicitly allowed
- **DO NOT** commit secrets, API keys, or `.env` files
- **DO NOT** force push to main
- Check `.gitignore` — raw data and venv should be excluded
- If `.gitignore` doesn't exist, create it using the template above before committing
