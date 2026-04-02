---
name: report-generator
description: Generate analysis reports in Markdown format. Use when the user needs a report, summary, or documentation of analysis results. Also covers report listing and index management.
---

# Report Generator

Create structured analysis reports from results.

**Called from:** AGENTS.md Step 6 (REPORT)
**Calls:** git-manager skill (to commit the report)

## Report Types

| Type | Path | Naming | When |
|------|------|--------|------|
| Daily | `reports/daily/` | `YYYY-MM-DD.md` | Daily market summary |
| Weekly | `reports/weekly/` | `YYYY-WNN.md` | Weekly analysis rollup |
| Analysis | `reports/analysis/` | `{analysis}_{subject}_{date}.md` | Ad-hoc analysis requests |

## Creating a Report

### Step 1: Choose Template

Read the appropriate template from the `templates/` directory.

If the analysis used a **preset** (from `config/analysis_presets.json`), use the preset's `report_template` field. The template file is at `templates/<report_template>`.

Otherwise, choose based on the analysis type:

| Template | File path | Use when |
|----------|-----------|----------|
| Standard | `templates/standard_report.md` | General analysis with full methodology |
| Executive Summary | `templates/executive_summary.md` | Brief overview, key metrics only |
| Detailed | `templates/detailed_analysis.md` | Deep-dive with background, comparisons, suggestions |

### Step 2: Fill In Content

Replace all `{PLACEHOLDER}` tokens in the template with actual data.

**Language rule:** Write the entire report in English (including explanations, findings, and insights). Keep headers, code blocks, file paths, and technical terms in English as well.

**Required sections** (every report must have these):
- **Executive Summary** — 2-3 paragraphs of key findings
- **Methodology** — data sources, scripts used, parameters
- **Results** — findings with tables/numbers
- **Reproducibility** — exact commands to reproduce the analysis

### Step 3: Save Report

Write the completed report to the correct directory:
```
reports/<type>/<filename>.md
```

Ensure the target directory exists before writing.

### Step 4: Update Index

Add an entry to `reports/index.json`:

```json
{
  "id": "<unique_id>",
  "title": "<Report Title>",
  "path": "reports/<type>/<filename>.md",
  "type": "<daily|weekly|analysis>",
  "created_at": "<ISO timestamp>",
  "datasets_used": ["<dataset_ids from catalog>"],
  "scripts_used": ["<script paths from registry>"],
  "tags": ["<tag1>", "<tag2>"],
  "summary": "<One sentence summary>"
}
```

Note: `path` is relative to the workspace root.

### Step 5: Commit

Use the **git-manager** skill:
- Stage: `reports/` + `reports/index.json`
- Message: `report: add <title>`

## Listing Reports

Read `reports/index.json` to see all generated reports with metadata. Filter by date, type, or tags as needed.

## Report Quality Checklist

Before delivering a report to the user:
- [ ] Executive Summary is clear and actionable
- [ ] Methodology section lists all data sources and scripts
- [ ] Results include actual numbers, not vague statements
- [ ] Reproducibility block has working commands
- [ ] All file paths referenced in the report actually exist
- [ ] Report is saved and `reports/index.json` is updated
