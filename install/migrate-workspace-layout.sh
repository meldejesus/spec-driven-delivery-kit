#!/usr/bin/env bash
set -euo pipefail

# migrate-workspace-layout.sh
#
# Migrates a workspace from the old scattered layout to the unified workflow/ layout:
#
#   worklog/                     → workflow/log/
#   workflow-archive-private/    → workflow/.archive/   (best-effort)
#
# Safe to run multiple times (idempotent). Never deletes source unless --clean is passed.
#
# Usage:
#   ./install/migrate-workspace-layout.sh --target /path/to/workspace [--clean] [--dry-run]

usage() {
  cat <<'USAGE'
Migrate workspace layout to unified workflow/ structure.

Usage:
  migrate-workspace-layout.sh --target /path/to/workspace [options]

Options:
  --target PATH   Workspace root to migrate.
  --clean         Remove source directories after successful migration.
  --dry-run       Print actions without changing files.
  -h, --help      Show this help.

What it moves:
  worklog/                  → workflow/log/
  workflow-archive-private/ → workflow/.archive/  (if present)

After migration, run:
  ./reinstall.sh /path/to/workspace
to pick up updated kit files (new paths in prompts, scripts, etc.).
USAGE
}

target=""
clean="0"
dry_run="0"

while [ "$#" -gt 0 ]; do
  case "$1" in
    --target) target="${2:-}"; shift 2 ;;
    --clean)  clean="1"; shift ;;
    --dry-run) dry_run="1"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [ -z "$target" ]; then
  echo "Missing required --target PATH." >&2
  usage >&2
  exit 2
fi

target="$(cd "$target" && pwd)"

run() {
  if [ "$dry_run" = "1" ]; then
    printf '[dry-run] %s\n' "$*"
  else
    "$@"
  fi
}

log() {
  if [ "$dry_run" = "1" ]; then echo "[dry-run] $1"; else echo "$1"; fi
}

echo "Target: $target"
echo "---"

# 1. worklog/ → workflow/log/
src_worklog="$target/worklog"
dest_log="$target/workflow/log"

if [ -d "$src_worklog" ]; then
  if [ -d "$dest_log" ]; then
    log "workflow/log/ already exists — merging worklog/ into it"
    run cp -rn "$src_worklog/." "$dest_log/"
  else
    run mkdir -p "$target/workflow"
    run mv "$src_worklog" "$dest_log"
    log "Moved: worklog/ → workflow/log/"
  fi
  if [ "$clean" = "1" ] && [ -d "$src_worklog" ]; then
    run rm -rf "$src_worklog"
    log "Removed: worklog/"
  fi
else
  log "worklog/ not found — skipping"
fi

# 2. workflow-archive-private/ → workflow/.archive/
src_archive="$target/workflow-archive-private"
dest_archive="$target/workflow/.archive"

if [ -d "$src_archive" ]; then
  if [ -d "$dest_archive" ]; then
    log "workflow/.archive/ already exists — merging workflow-archive-private/ into it"
    # Flatten: workflow-archive-private/workflow/<ticket>/ → workflow/.archive/<ticket>/
    if [ -d "$src_archive/workflow" ]; then
      run cp -rn "$src_archive/workflow/." "$dest_archive/"
    else
      run cp -rn "$src_archive/." "$dest_archive/"
    fi
  else
    run mkdir -p "$target/workflow"
    if [ -d "$src_archive/workflow" ]; then
      run mv "$src_archive/workflow" "$dest_archive"
      log "Moved: workflow-archive-private/workflow/ → workflow/.archive/"
    else
      run mv "$src_archive" "$dest_archive"
      log "Moved: workflow-archive-private/ → workflow/.archive/"
    fi
  fi
  if [ "$clean" = "1" ] && [ -d "$src_archive" ]; then
    run rm -rf "$src_archive"
    log "Removed: workflow-archive-private/"
  fi
else
  log "workflow-archive-private/ not found — skipping"
fi

echo "---"
echo "Migration complete."
echo ""
echo "Next: reinstall kit files to pick up updated paths:"
echo "  ./reinstall.sh $target"
