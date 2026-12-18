---
policy: relay
version: v2
---

# Relay Policy

## Append-only rule

Every agent that writes to a shared file must use shell append only:

  echo "<text>" >> <file>

Never open a shared file with an edit tool. Never rewrite a shared file.
Shared files: `thread.md`, `test.md`, `handoff.md`, `.active-workflow.md`.

## .active-workflow.md write guard (required)

Before writing stage completion to `.active-workflow.md`:

1. Read the current `last_completed_stage` value.
2. If it already equals the current stage, skip the write (stage already
   completed on a prior run — do not overwrite).
3. Otherwise write: `last_completed_stage: <stage>`, `next_stage: <next>`.

## Stage entry check (required)

At the start of each stage prompt, read `.active-workflow.md`.
If `next_stage` does not equal the current stage, stop and report:

  "Active workflow shows next_stage: <value>. Run `run <value>` instead."

## thread.md convention

- Each entry header: `## <Agent> (<Role>) — YYYY-MM-DD HH:MM`
- End every entry with: `Next: <Role> — <what>`
- Reviewer receipt: append `## Reviewer acknowledged — YYYY-MM-DD` on session start
- At most two review rounds per stage; then write `Ready for User` and stop.

## Relay handoff (tmux mode)

Direct `tmux send-keys` from stage prompts is forbidden. Use `relay.py` instead —
it checks the composer is empty before injecting and tracks delivery receipts.

When `Mode: tmux` is set in `thread.md`, the Writer enqueues a handoff after
each stage completion. The Reviewer acknowledges on receipt. When `Mode: manual`,
all relay steps are skipped and behavior is identical to today.

**Writer (after thread append):**
```bash
python3 workflow-scripts/relay/relay.py --workspace . start
python3 workflow-scripts/relay/relay.py --workspace . enqueue \
  --thread workflow/<ticket>/thread.md \
  --entry "## <exact heading of your entry>" \
  --role Reviewer
```
Print the returned handoff ID. If status is `needs_attention`, print:
`WARNING: Handoff <id> not delivered. Check Reviewer pane and run: python3 workflow-scripts/relay/relay.py --workspace . status --id <id>`

**Reviewer (first action on receiving a handoff):**
```bash
python3 workflow-scripts/relay/relay.py --workspace . ack --id <id-from-message>
```
Then after appending findings to thread.md, enqueue a return handoff with `--role Writer`.
