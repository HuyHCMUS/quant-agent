---
name: script-runner
description: Run, list, and manage Python analysis scripts. Use when the user asks to run an analysis, check available scripts, or create a new script. Also covers script registry management.
---

# Script Runner

Manage and execute Python scripts in the `scripts/` directory.
The `scripts/registry.json` file is the single source of truth for all available scripts.

**Called from:** AGENTS.md Step 4 (EXECUTE), other skills
**Calls:** git-manager skill (after creating new scripts)

## Listing Available Scripts

**Always do this before writing a new script.**

Read `scripts/registry.json` — it contains every registered script with:
- `name`, `path`, `description`
- `category` (analysis, collectors, utils)
- `inputs` (parameter names and descriptions)
- `outputs` (output file patterns)
- `tags` (for search/matching)

## Running a Script

1. Find the script in `scripts/registry.json`
2. Read its `inputs` to know the required params
3. Activate venv and run:
   ```bash
   venv\Scripts\activate && python scripts/<path from registry> <args>
   ```

### Before Running
- Verify the script file exists at `scripts/<path>`
- If unsure about params, read the script file — all scripts have a docstring header with Usage/Inputs/Outputs
- Ensure input data files exist
- All scripts support `--help`

### After Running
- Check exit code (0 = success)
- Check stderr for errors
- Verify output files were created and are non-empty
- If the script produced new processed data → add an entry to the `"processed"` array in `data/catalog.json` with: `id`, `name`, `path` (relative to workspace root), `source_dataset` (id of input data), `script`, `params`, `created_at`

## Creating a New Script

Only when NO suitable script exists in `scripts/registry.json`.

### Categories and Locations

Every script MUST belong to one of these categories and directories:

- `analysis`   → saved under `scripts/analysis/`
- `collectors` → saved under `scripts/collectors/`
- `utils`      → saved under `scripts/utils/`

Rules:
- Do **not** create Python files directly under `scripts/` (always use the proper subdirectory).
- For `utils` scripts:
  - Treat them as generic helpers or experiments, not core research workflows.
  - Default output locations should be under `data/utils/` (or another dedicated utility subdirectory), never at the workspace root.
  - Only register them in `scripts/registry.json` if they are reusable and stable.

### Procedure

1. **Check registry**: Read `scripts/registry.json`, search by tags and category
2. **Plan**: Define inputs, outputs, method, dependencies
3. **Write code** following this template:

```python
"""
Script: <name>.py
Description: <what it does>

Usage:
    python <name>.py --input_file <path> --output_dir <path>

Inputs:
    --input_file: <description>
    --output_dir: <description>

Outputs:
    - <output_file>: <description>
"""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input_file", required=True, help="Path to input data")
    parser.add_argument("--output_dir", required=True, help="Output directory")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # ... core logic ...

    print(f"Results saved to {output_dir}")


if __name__ == "__main__":
    main()
```

4. **Save** to `scripts/<category>/<snake_case_name>.py`
5. **Test** with small data to confirm it works
6. **Register** — add entry to `scripts/registry.json`:

```json
{
  "name": "<name>",
  "path": "<category>/<name>.py",
  "description": "<what it does>",
  "category": "<analysis|collectors|utils>",
  "inputs": {"input_file": "Path to input data", "output_dir": "Output directory"},
  "outputs": ["output_file.csv"],
  "tags": ["tag1", "tag2"]
}
```

7. **Commit**: Use the **git-manager** skill — `feat: add <name> script`

## Error Handling

- **ImportError**: Check if the library is in `requirements.txt` and venv is activated
- **FileNotFoundError**: Verify input paths exist (check `data/catalog.json` for data files)
- **Script timeout (~300s)**: Reduce data range or split into batches
- **Python exception**: Read stderr, fix the issue, re-run
- All errors → log to `logs/errors.log` (see AGENTS.md Error Recovery)
