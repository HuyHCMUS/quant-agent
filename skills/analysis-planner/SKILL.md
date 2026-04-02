---
name: analysis-planner
description: Plan analysis workflows before creating or running any scripts. Use when the user states a research question or vague idea and you need to design datasets, scripts, and reports.
---

# Analysis Planner

Design end-to-end analysis workflows before touching data or scripts.

**Called from:** AGENTS.md Step 2 (PLAN)  
**Calls:** data-collector, script-runner, report-generator

## When to Use

Use this skill whenever:
- The user describes a research question or idea (e.g., "analyze BTC volatility", "compare symbols", "study volume vs price").
- You are unsure which scripts or datasets are needed.
- `scripts/registry.json` and/or `data/catalog.json` are empty or incomplete.

## Planning Checklist

For every analysis request, produce a short written plan covering:

1. **Objective**
   - What is the exact question?
   - What does "success" look like for the user?

2. **Scope**
   - Symbols (e.g., BTCUSDT, ETHUSDT, others).
   - Time horizon (e.g., last 7 days, Q1 2024, full history).
   - Granularity (e.g., 1m klines, 15m windows, daily aggregates).

3. **Data Requirements**
   - Type(s) of data: klines, orderbook, derived features, etc.
   - Source(s): Binance, local CSVs, existing processed outputs.
   - Expected size and any constraints (performance, storage).

4. **Analysis Steps**
   - Transformations, metrics, or models you need (e.g., flip counts, correlations, distributions).
   - Whether anything can reuse existing scripts vs. needing new ones.

5. **Outputs**
   - Final deliverables: Markdown report, CSV tables, charts, or all of them.
   - How the user will consume them (quick summary vs deep dive).

6. **Reproducibility**
   - How the workflow will be run again later (scripts, presets, commands).

## Step 1: Inspect Current Workspace

Before proposing any plan:

1. Read `scripts/registry.json` to see existing scripts (if any).
2. Read `data/catalog.json` to see existing datasets (if any).
3. Optionally read `config/analysis_presets.json` to see reusable presets.

From this, classify each requirement in the plan as:
- **Existing**: already satisfied by current scripts/data.
- **To create**: requires new scripts or data collection.

## Step 2: Choose a Strategy

For each required step in the pipeline:

- Prefer **reusing** existing scripts and datasets when they are a close match.
- If no close match exists, use `script-runner` and/or `data-collector` later to:
  - Design a new script (name, category, inputs/outputs, tags).
  - Design new collection tasks to populate `data/`.

Write this strategy down as a numbered list so it can be executed later.

Example structure:

1. Clarify exact objective and symbols.
2. Check for existing klines data in `data/catalog.json`.
3. If missing, plan a collection step (which symbols, interval, days).
4. Decide whether a new analysis script is required.
5. Plan how outputs map into a report (sections and key metrics).

## Step 3: Map Plan to Files

Translate the high-level plan into concrete file-level actions:

- **Data**
  - Which dataset IDs should appear in `data/catalog.json` once created?
  - Where will raw data be stored (paths under `data/raw/` or `data/processed/`)?

- **Scripts**
  - Which entries should exist in `scripts/registry.json`?
  - For each script: proposed `name`, `path`, `category`, `inputs`, `outputs`, `tags`.

- **Presets (optional)**
  - If this analysis is likely to be reused, define a new preset for `config/analysis_presets.json` with:
    - `name`, `description`
    - `scripts`
    - `data_requirements`
    - `params`
    - `report_template`

## Step 4: Document the Plan for Execution

At the end of planning, produce a short, structured summary that later skills can follow:

- A bullet list of **steps** (DATA → SCRIPTS → EXECUTION → REPORT).
- Explicit references to file paths and IDs that should be used or created.
- Which skills should be invoked for each step (`data-collector`, `script-runner`, `report-generator`).

This summary should be concise enough to act as a checklist in a later session.

## What This Skill Does NOT Do

- Does **not** actually fetch data (that is `data-collector`).
- Does **not** run or write scripts (that is `script-runner`).
- Does **not** generate reports (that is `report-generator`).

It only designs and documents the workflow so other skills can execute it reliably.

