# workflow/log/

Small personal status workspace for current priorities and chronological work
logs.

## Files

```text
workflow/log/
  dashboard.md    Current work grouped by status.
  daily-log.md    Append-only checkout/commit/manual work log.
  scripts/        Optional sync, enrichment, and Git hook helpers.
  README.md       This guide.
```

## Daily Workflow

Use `workflow/log/dashboard.md` for the current picture:

- `Ticket Work` for ticket-backed work by status.
- `Workspace Work` for local repo and environment cleanup.
- `Follow-Ups` for loose ideas that may become tickets.
- `Notes` for short worklog-adjacent context.

Use `workflow/log/daily-log.md` for chronological activity captured by hooks or
manual log entries.

For routine cleanup, ask the agent to `update worklog`.

## Auto-Logging

The optional scripts under `workflow/log/scripts/` can log checkout and commit
activity. Configure the hook path from the installed workspace root:

```bash
git config --global core.hooksPath "$PWD/workflow/log/scripts/hooks"
```

If your main source repo is not the workspace root, set:

```bash
export WORKLOG_REPO_PATH="/path/to/source/repo"
```

## Manual Log Entry

```bash
python3 workflow/log/scripts/worklog-entry.py checkout feature/example
python3 workflow/log/scripts/worklog-entry.py commit feature/example "short note"
```

## Search Related Tickets

Search active and archived workflow tickets from the workspace root:

```bash
python3 workflow/log/scripts/workflow-search.py 'document uploader' syllabus vault
```

All terms must appear somewhere in a ticket's notes. Add `--any` to match any
term. Results include copyable ticket IDs, matching context, and file paths.
