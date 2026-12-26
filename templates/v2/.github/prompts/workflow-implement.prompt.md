---
name: workflow-implement
description: Run the implementation phase. Executes plan.md tasks, validates final build, and journals to handoff.md and test.md after every task.
tools: [read, write, edit, terminal, search, agent]
agent: Implementer
auto-read:
  - workflow/${ticket}/.state.md
  - workflow/.active-workflow.md
  - workflow/${ticket}/prompt.md
  - workflow/${ticket}/plan.md
  - .github/policies/relay.md
---

# Stage Entry Check

If `ticket` provided: read `workflow/<ticket>/.state.md` if exists; fall back to
`.active-workflow.md`. Check `next_stage == implement`.

If no `ticket`: read `workflow/.active-workflow.md` → `active_ticket` → read
that ticket's `.state.md`. Check `next_stage == implement`.

Report mismatch: "workflow/<ticket>/.state.md shows next_stage: <value>."

# Inputs

- ticket: ${input:ticket}       # optional — read from .active-workflow.md if omitted
- output_dir: ${input:output_dir}
- context: ${input:context}
- --inspect                     # optional — per-task expectation gates for code-change tasks

# 0. Resolve Inputs

Read from `workflow/<ticket>/.state.md` (fallback: `workflow/.active-workflow.md`) for any omitted values. Read `context` files and inline context if provided. Read the last 40 lines of `${output_dir}/handoff.md` (use `offset`) unless investigating a prior decision.

# Context to Load

Read `${output_dir}/prompt.md` (contract), `${output_dir}/plan.md` (find first `[ ]` task), `${output_dir}/handoff.md`, `${output_dir}/test.md`. Read `${output_dir}/pre-context.md` and last 5 thread entries if they exist. Apply the writing guide from `.github/skills/writing-style-guide/SKILL.md`.

Create handoff.md and test.md if they do not yet exist.

# Perf-Gate Check

Read the `## Perf-Gate` line in plan.md. If `Y`: load `.github/skills/perf-gate/SKILL.md` and apply to hot-path tasks; append findings to test.md under `### Perf-Gate`. If `N`: skip. If missing: ask the user to update plan.md first.

# Execution Rules

- Execute tasks one at a time, in plan.md order.
- **Check reuse** before writing new code and before finalizing the diff. Name what was reused in the change summary.
- **If `--inspect`:** before each code-change task, state what you expect to produce; after, confirm the diff matches; wait for human approval before committing. Pass-through tasks (build, test, lint) run automatically.
- **After each task:**
  1. Explain the change (what, why, tradeoffs) in 3–5 bullets. Include a plain-language summary with any approval request.
  2. Wait for explicit human approval. Apply requested changes and re-explain before asking again.
  3. On approval: update handoff.md, update test.md, mark task `[x]` in plan.md, commit using `git commit -m "<verb-first imperative, ≤72 chars>"`. Stage only this task's files/hunks. Never `git add -A`.
- Task fails ≥3 times: mark `[FAILED]`, propose pivot, stop for human approval.
- **Final build validation is mandatory:**
  After all tasks, run `yarn nx affected --target=build` (or the plan-specified command). Append PASS/FAIL to test.md under `### Final build validation`. Fix failures and rerun. If build cannot run, ask the user to run locally or waive before announcing Stage Complete.
- If terminal tools are disabled: mark terminal-dependent tasks `[SKIPPED — terminal unavailable]`, add a `## Blocked` section in handoff.md. Build gate still blocks End State unless waived.

# handoff.md entry (append after each task)

```md
## Task: <name> — <timestamp>
### Success
- <what worked>
### Friction
- <errors, surprises> (or "none")
### State Summary
- Done: <cumulative list>
- In progress: <current>
- Blocked: <if any>
- Next: <next plan.md task>
```

# test.md entry (append after each task)

```md
### <task name>
<PASS|FAIL> — <key output line>
```
If no test ran: `N/A — no test artifact for this task`

# End State

When all tasks are `[x]` and final build has a PASS entry:

**Write guard:** Read `last_completed_stage` from `workflow/<ticket>/.state.md`.
If already `implement`, skip. Otherwise write to `workflow/<ticket>/.state.md`:

```
last_completed_stage: implement
next_stage: review
available_next_commands: "run review"
updated_by: workflow-implement
```

Update `workflow/.active-workflow.md` pointer: `active_ticket: <ticket>`,
`state_file: workflow/<ticket>/.state.md`, `updated_at: <ISO8601>`.

**Thread append (non-solo only):** Append to `workflow/<ticket>/thread.md`:
```
## <Agent> (Writer) — YYYY-MM-DD HH:MM
Stage: Implementation complete.
Tasks done: [N/N]. Final build: PASS. Files changed: [brief list].
Next: Reviewer — run review (Gate D)
```
In solo mode, set `Next: User — approve, then run review`.

**Relay handoff (tmux mode only):** Read the `Mode` line from the relay
configuration block in `workflow/<ticket>/thread.md`. If `Mode: tmux`, follow
the relay handoff steps in `.github/policies/relay.md`. If `Mode: manual`, skip.

Announce: "Stage Complete: Implementation (Gate C)."

STOP and wait for human to invoke the Reviewer.
