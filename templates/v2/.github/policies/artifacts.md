---
policy: artifacts
version: v2
---

# Artifacts Policy

## Required artifacts per stage

| Stage | Required files |
|---|---|
| Contract | `prompt.md`, `reproduce.md`, `index.md` |
| Plan | `plan.md`, `codebase-scan.md` |
| Implement | `test.md`, `handoff.md` (updated) |
| Review | `review.md`, `pull-request.md` |
| Closeout | `overview.md`, updated `lessons-learned.md` |

## Required frontmatter fields

Stage prompts must include at minimum:
- `ticket:` — ticket identifier
- `stage:` — current stage name
- `gate:` — gate letter (A–E)

## "Structurally identical" definition (K5)

Two artifacts are structurally identical when they share:
1. The same stage gate markers (e.g., `## Gate A`, `last_completed_stage:` fields).
2. The same artifact file names (the files listed in the table above are present).
3. The same required frontmatter fields (all fields listed above are present).

Allowed differences between MCP and file-based runs:
- Timestamps (date fields, entry timestamps in thread.md)
- Free-text content (prose descriptions, ticket bodies, findings text)

## .active-workflow.md fields

| Field | Type | Purpose |
|---|---|---|
| `ticket` | string | Ticket identifier |
| `ticket_url` | string | URL or empty string |
| `output_dir` | string | Relative path to workflow output dir |
| `last_completed_stage` | string | Most recently completed stage |
| `next_stage` | string | Stage the agent should run next |
| `available_next_commands` | string | Human-readable next command hint |
| `solo` | bool | True if single-agent (no Reviewer) |
| `source` | string | `local-file` or `mcp` |
