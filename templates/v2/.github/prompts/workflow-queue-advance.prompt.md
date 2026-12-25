# Stage 3 — Queue Advance
#
# Included by workflow-closeout.prompt.md after the Promotion approval gate.
# Queue logic runs only inside the closeout prompt. Reading or writing
# queue.md from any other stage is a bug.

**Enforcement guard (AC-07, R-05):** Read `next_stage` from
`workflow/.active-workflow.md`. If it does not equal `closeout`, skip this
entire Stage 3 and proceed to End State.

## 3a. Check for queue

Check whether `workflow/queue.md` exists and contains at least one valid entry
(non-comment, non-blank line). If not:

```
Queue empty. Pipeline complete.
```

Proceed to End State. Do not start a new ticket.

## 3b. Read and validate next entry

Read the first valid entry from `workflow/queue.md`. Call it `<next>`.

**Pre-context check (AC-05):** Check whether `workflow/<next>/pre-context.md`
exists. If missing:

```
[Queue] ERROR: workflow/<next>/pre-context.md not found.
Create this file with a description of the work, then re-run closeout.
```

Leave the queue entry intact. Proceed to End State without starting a contract.

## 3c. Complete Gate E for current ticket

Before archiving, record closeout completion while `workflow/<ticket>/` still
exists and `.active-workflow.md` still points at `<ticket>`:

1. Append to `workflow/<ticket>/thread.md`:
   ```
   ## <Agent> (Writer) — <timestamp>

   Stage: Closeout (Gate E) complete. Queue advance triggered.
   Next ticket: <next>

   Next: User — push branch, open PR when ready; queue continues automatically.
   ```
2. Update `workflow/.active-workflow.md` (these two fields only):
   ```
   last_completed_stage: closeout
   next_stage: push-pr
   ```

## 3d. Archive completed ticket

**Idempotency check (AC-09):** If `<workspace-root>/workflow/.archive/<ticket>/`
already exists AND `workflow/<ticket>/` is absent, the archive step completed in
a prior interrupted run — skip the `mv` and proceed to 3e.

Otherwise:

1. If `workflow/.archive/` does not exist, create it:
   - macOS: `mkdir -m $(stat -f "%p" workflow/ | tail -c 4) <workspace-root>/workflow/.archive`
   - Linux: `mkdir -m $(stat -c "%a" workflow/) <workspace-root>/workflow/.archive`
2. Run: `mv workflow/<ticket>/ <workspace-root>/workflow/.archive/<ticket>/`
3. If `mv` exits non-zero: surface the full error and both paths. Leave source
   folder intact. Leave queue entry intact. Track failure count (see §3g).
   Abort to End State.

## 3e. Pop queue entry

Remove the first valid entry from `workflow/queue.md`. Preserve all header
comments and remaining entries. If write fails: track failure count (§3g).
Surface error. Abort to End State.

## 3f. Update state and log

Write to `workflow/.active-workflow.md`:

```
ticket: <next>
output_dir: workflow/<next>
last_completed_stage: ""
next_stage: contract
available_next_commands: "run contract"
source: local-file
updated_by: workflow-closeout-queue
```

If write fails: warn the user the archive is complete but state is inconsistent.
Provide the exact content above for manual recovery. Track failure count (§3g).

Log the transition (required — Observability NFR):

```
[Queue] Completed: <ticket> → archived to <workspace-root>/workflow/.archive/<ticket>/
[Queue] Next: <next>
[Queue] Timestamp: <ISO8601>
```

## 3g. Three-failure retry/rollback protocol (§3.7)

If any single step (3d, 3e, or 3f) has failed three consecutive times:

1. Stop and surface all three error messages.
2. Restore pre-attempt state:
   - Re-add `<next>` as the first entry in `workflow/queue.md` if it was removed.
   - Revert `workflow/.active-workflow.md` to `last_completed_stage: closeout`.
3. Display: `To retry manually: run contract ticket=<next>`
4. Stop. Require explicit user approval before attempting a fourth time.

**Mid-sequence partial failure** (3d succeeded, 3f failed): warn the user that
the archive is complete but the active workflow state is inconsistent. Provide
the exact `.active-workflow.md` content from §3f for manual recovery.

## 3h. Auto-start next contract (AC-04)

After §3f completes successfully, load and follow
`workflow-contract.prompt.md` for `ticket=<next>`. Do not stop first; proceed
directly into the contract stage for the next ticket.
