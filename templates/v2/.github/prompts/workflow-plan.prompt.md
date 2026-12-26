---
name: plan
description: Generate plan.md and codebase-scan.md from the approved contract.
agent: Plan-Agent
infer: false
target: vscode
auto-read:
  - workflow/${ticket}/.state.md
  - workflow/.active-workflow.md
  - workflow/${ticket}/prompt.md
  - workflow/${ticket}/pre-context.md
  - .github/policies/relay.md
tools: [read, write, search, atlassian/atlassian-mcp-server/*]
---

# Stage Entry Check

If `ticket` input is provided: read `workflow/<ticket>/.state.md` if it exists;
fall back to `workflow/.active-workflow.md`. Check `next_stage == plan`. If not,
stop and report: "workflow/<ticket>/.state.md shows next_stage: <value>."

If no `ticket` provided: read `workflow/.active-workflow.md`. Derive ticket from
`active_ticket` field. Check `next_stage == plan` from the ticket's `.state.md`.

# Inputs

- ticket: ${input:ticket}       # optional — read from .active-workflow.md if omitted
- output_dir: ${input:output_dir}
- context: ${input:context}     # optional — additional context file paths

# 0. Normalize Inputs

1. **Active workflow fallback:** If `ticket` or `output_dir` omitted, read from
   `workflow/.active-workflow.md` (`active_ticket` field), then from
   `workflow/<ticket>/.state.md`.
2. **Short ID or URL:** expand to full URL; derive `output_dir` from ticket ID if not provided.
3. **Context files and inline context:** read and treat as authoritative alongside the contract.

# Context to Load

Read `${output_dir}/prompt.md` (the approved contract). Read `${output_dir}/pre-context.md` and the last 5 entries of `${output_dir}/thread.md` if they exist. Read `.github/lessons-learned.md` to surface relevant lessons as pre-flight notes in plan.md. Apply the writing guide from `.github/skills/writing-style-guide/SKILL.md` on the first draft.

Do **not** modify or reinterpret the contract.

# 1. Analyze the Contract

Extract from prompt.md: acceptance criteria, constraints, NFRs, risks, evidence strategy.

# 2. Reuse Audit

Before decomposing tasks, search for existing behavior — utilities, hooks, constants, selectors. Record candidates in codebase-scan.md. Reuse when the abstraction shares the same business meaning, inputs, and lifecycle. Record why any candidate is unsuitable rather than forcing reuse.

# 3. Decompose Into Atomic Tasks

Each task: ≤15 minutes. Each AC maps to ≥1 task. Use this format:

```md
### T01 — <action title>

- [ ] @local · <time>
- **Purpose:** Why this task is needed.
- **Files:** Exact targets or codebase-scan.md reference.
- **Changes:**
  - One concrete action per bullet.
- **Verify:** Observable result and evidence check.
```

**Task design:**
- Thin tracer bullets: each task cuts all layers (UI → logic → data).
- State dependencies explicitly: "Blocked until T03 is complete."
- Split tasks that take >15 minutes to verify.
- Final validation task: run focused tests/lint + `yarn nx affected --target=build`; record PASS/FAIL in test.md. If the repo uses a narrower build command, name it and explain.

**Orchestration tags (one per task):** `@local`, `@subagent`, `@background`.

**Failure pivot:** Task fails ≥3 attempts → mark `[FAILED]`, propose alternative, stop for human approval.

# 4. Perf-Gate Field (required)

Scan the plan and codebase-scan for: `migration`, `endpoint`, `query`, `loop`, `batch`, `models/`, `index`, `cache`, `allocate`, `stream`, `worker`. If any match, set `Perf-Gate: Y — <reason>`. If none, set `Perf-Gate: N — <reason>`. Include at the top of plan.md:

```md
## Perf-Gate
Perf-Gate: [Y|N] — <reason>
```

# 5. Output

**plan.md** (`${output_dir}/plan.md`): atomic task list with every AC mapped, evidence mapping table (Tasks → ACs → Evidence), Perf-Gate field, pre-flight notes from lessons-learned.

**codebase-scan.md** (`${output_dir}/codebase-scan.md`): workflow position block, systemic risks, per-file entries (path, task reference, current code, fix sketch, verification greps), reuse decisions. Keep in sync with plan.md: any task add/remove updates the scan in the same operation.

# 6. Stage Completion

**Write guard:** Read `last_completed_stage` from `workflow/<ticket>/.state.md`.
If already `plan`, skip the write. Otherwise write to `workflow/<ticket>/.state.md`:

```
last_completed_stage: plan
next_stage: implement
available_next_commands: "run implement"
updated_by: workflow-plan
```

Update `workflow/.active-workflow.md` pointer: `active_ticket: <ticket>`,
`state_file: workflow/<ticket>/.state.md`, `updated_at: <ISO8601>`.

**Thread append (non-solo only):** Append to `workflow/<ticket>/thread.md`:
```
## <Agent> (Writer) — YYYY-MM-DD HH:MM
Stage: Plan (Gate B) complete.
Tasks: [N] tasks across [M] ACs. Perf-Gate: [Y/N].
Next: Reviewer — run independent-review on plan.md
```
In solo mode, set `Next: User — approve Gate B`.

**Relay handoff (tmux mode only):** Read the `Mode` line from the relay
configuration block in `workflow/<ticket>/thread.md`. If `Mode: tmux`, follow
the relay handoff steps in `.github/policies/relay.md`. If `Mode: manual`, skip.

**Final message:**
> "Plan written. Review `${output_dir}/plan.md` and `${output_dir}/codebase-scan.md`. Approve Gate B to proceed to implement, or request revisions."

STOP. Wait for human approval.
