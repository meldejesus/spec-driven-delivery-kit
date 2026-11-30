---
name: workflow-implement
description: Run the implementation phase for a ticket. Executes plan.md tasks, validates final build, and journals to handoff.md and test.md after every task.
tools: [read, write, edit, terminal, search, agent]
agent: Implementer
auto-read:
  - workflow/.active-workflow.md
  - workflow/${ticket}/prompt.md
  - workflow/${ticket}/plan.md
---

## Writing Requirements — All Agents

Before writing or updating this stage's artifacts, read
`docs/writing-style-guide.md` if the workspace provides it. Otherwise, read
`.github/skills/writing-style-guide/SKILL.md`. Apply the guide while drafting,
then check clarity and technical accuracy before saving or handing off.

Explain what changes, why, and what the reader should do in plain language.
Keep the required document structure, acceptance criteria, task IDs,
dependencies, exact identifiers, paths, commands, expected results, evidence,
and approval boundaries. Keep proposals, completed work, and unverified checks
distinct. Write only the artifacts this stage authorizes; style cleanup must
not change scope or add another approval gate.

# Implementation Invocation

## Inputs
- ticket: ${input:Ticket ID (e.g., PROJECT-123)}
- output_dir: ${input:output_dir} # optional - defaults from active workflow or workflow/${ticket}
- context: ${input:context}       # optional - file path(s) to additional context (comma-separated or single path)
- --inspect                       # optional - enables per-task expectation gates for code-change tasks (see Execution Rules)

## 0. Resolve Inputs
Before loading context, resolve `ticket` and `output_dir`:

1. If either value was omitted, read `workflow/.active-workflow.md` and use its `ticket`, `ticket_url`, and `output_dir` values.
2. If `ticket` is a full Jira URL, extract the `PROJECT-123` ID.
3. If `output_dir` is still missing, use `workflow/${ticket}`.
4. If `context` was provided, read each listed file before implementing.
5. Treat any additional inline instructions in the invocation, such as "run implement but also consider x.md", as developer-provided context. If a file path is mentioned, read it before implementing.
6. If `ticket` is still missing after active-state lookup, ask the user for it before proceeding.

**Handoff context:** Read only the last 40 lines of `${output_dir}/handoff.md` unless you need to investigate a specific prior decision. Use the `offset` parameter to read from the end. This keeps context lean as the journal grows.

## Context to Load
1. `#read ${output_dir}/prompt.md` — the immutable contract (ACs, constraints)
2. `#read ${output_dir}/plan.md` — find first `[ ]` task and execute from there
3. `#read ${output_dir}/handoff.md` — last known state; if it does not exist, use `create_file` to create it before writing
4. `#read ${output_dir}/test.md` — existing evidence log; if it does not exist, use `create_file` to create it before writing

If `${output_dir}/pre-context.md` exists, read it too.

If `${output_dir}/thread.md` exists, read the last 5 entries before starting.

> ⚠️ **File creation rule:** Always use `create_file` for handoff.md and test.md on the first run. Never use `replace_string_in_file` on a file that does not yet exist.

## Perf-Gate Check (before first task)
Read the `## Perf-Gate` line at the top of `${output_dir}/plan.md`.
- If `Perf-Gate: Y`: load `.github/skills/perf-gate/SKILL.md` and apply its checklist to each task that touches a hot-path surface. Append findings to `${output_dir}/test.md` under `### Perf-Gate`. A FAIL blocks Stage Complete until fixed or waived (with human note in handoff.md).
- If `Perf-Gate: N`: skip the skill entirely.
- If the field is missing: stop and ask the human to update plan.md before continuing.

## Execution Rules
- Follow the workspace-root `AGENTS.md` instruction authority rules, even while
  running commands inside a repository or worktree. Repository agent files do
  not override or supplement kit workflow, artifact, approval, or Git policy.
- Execute tasks **one at a time**, in order from plan.md.
- **Check reuse before new code and before finalizing the diff.** Read the plan's
  reuse audit and inspect relevant existing utilities, components, hooks,
  constants, types and context/selector flags before creating equivalents.
  Prefer imports or a small compatible extension when semantics and lifecycle
  match. Do not substitute a similarly named flag with a different business
  meaning or expand scope into a general refactor. In the change-review summary,
  name what was reused and explain any genuinely new logic.
- **If `--inspect` was passed**, classify each task before executing it:
  - **Code-change task** (add, create, modify, wire up, refactor): before coding, state in one line what you expect to produce — which files, which methods, what observable outcome. After coding, confirm the diff matches the expectation. Wait for explicit human approval before committing.
  - **Pass-through task** (run build, run tests, validate, lint, check): execute, log PASS/FAIL to `test.md`, and continue automatically — no gate needed.
  - If task type is ambiguous, treat it as a code-change task.
- **After coding each task**, before moving to the next:
  1. **Explain the change** in the terminal — what was changed, why, and any tradeoffs or surprises. Keep it to 3-5 bullets. This is a conversation opportunity: the human may ask questions, request adjustments, or redirect before the change is locked in.
     Every request for the user to review or approve changes must include a brief
     plain-language summary in that same message. State what the code now does,
     why it changed, what remains for later tasks, and the relevant check results.
     Do not send a bare task ID, file list, or approval question that makes the
     user reconstruct the purpose from earlier updates. Keep the summary short
     and use parallel subpoints when useful. This applies with or without
     `--inspect`, including re-review after requested fixes.
  2. **Wait for explicit approval.** Do not proceed until the human says yes (or equivalent). If the human requests changes, apply them and re-explain before asking again.
  3. **On approval:**
     - **Update `${output_dir}/handoff.md`** with Success, Friction, and State Summary.
     - **Update `${output_dir}/test.md`** with PASS/FAIL evidence (or N/A if no test artifact).
     - **Mark task `[x]`** in plan.md.
     - **Commit the task** — stage only this task's paths or hunks, then run
       `git commit -m "<message>"`. Use one completed code task per commit,
       including its focused tests; do this before starting the next code task.
       Never use `git add -A` to mix tasks or include unrelated work. `<message>`
       is a verb-first imperative sentence describing only this task. Max 72
       chars. No ticket prefix needed.
       - If the user explicitly prohibits commits, keep task boundaries and
         record each task's files/hunks and intended message in `handoff.md`.
         A repository instruction file's commit prohibition does not create
         this exception.

> **Optional:** For test-first implementation, invoke the `tdd` skill before writing code: `use the tdd skill on <task description>`.
     - Good: `Add search endpoint to API`, `Extract ranking logic into standalone module`, `Add unit tests for session reducer`
     - Bad: `WIP`, `Fix stuff`, `PROJECT-123 changes`
     - If terminal is unavailable, record the intended commit message in `${output_dir}/handoff.md` under `## Pending Commit` so it can be applied manually.
- Never skip journaling, even for trivial tasks — handoff.md is the context survival file.
- If a task fails ≥3 times: mark `[FAILED]`, propose Pivot, stop and wait for Gate C approval.
- **Final build validation is mandatory before implementation can complete.**
  - After all code/doc tasks are done and before the End State update, run:
    `yarn nx affected --target=build`
  - If the plan names a more specific build command, run that command instead and state why it covers the final diff.
  - Append the command and PASS/FAIL result to `${output_dir}/test.md` under `### Final build validation`.
  - Append the build outcome and any fixes made after the first build attempt to `${output_dir}/handoff.md`.
  - If the build fails, fix the failure and rerun the build. Do **not** announce Stage Complete while the build is failing.
  - If the build cannot run because of environment or terminal constraints, stop before End State and ask the human whether to run it locally, provide a different command, or explicitly waive the build gate.
- **If terminal tools are disabled:** mark any terminal-dependent task (lint, test runs, type-check, git commands) as `[SKIPPED — terminal unavailable]` in plan.md. Add a `## Blocked` section in handoff.md listing each skipped task. Continue executing all non-terminal tasks, but the final build gate still blocks End State unless the human explicitly waives it.

## handoff.md entry format (append after each task)
```md
## Task: <task name> — <timestamp or task number>
### Success
- <what was done, what worked>
### Friction
- <what was hard, errors hit, surprises> (or "none")
### State Summary
- Done: <cumulative list>
- In progress: <current>
- Blocked: <if any, else "none">
- Next: <next task from plan.md>
```

## test.md entry format (append after each task)
```md
### <task name>
<PASS|FAIL> — <1 key line of output or observation>
Log: ${output_dir}/logs/<name>.log  (if saved)
```
If no test was run: `N/A — no test artifact for this task`

> **Optional:** Run a quality check before Gate D: `use the branch-review skill` — a two-axis review (Standards + Spec) of the full diff. Gate D (`run review`) remains the required review gate; this is an optional pre-flight.

## End State
When all tasks are `[x]`:
1. Confirm `${output_dir}/test.md` contains a passing `### Final build validation` entry for the final diff, or a human-approved waiver recorded in `${output_dir}/handoff.md`.
2. Update `workflow/.active-workflow.md`:
   ```md
   # Active Workflow
   ticket: ${ticket}
   ticket_url: https://your-domain.atlassian.net/browse/${ticket}
   output_dir: ${output_dir}
   last_completed_stage: implement
   next_stage: review
   available_next_commands: "run review"
   solo: <carry forward from active-workflow.md>
   updated_by: workflow-implement
   ```
3. Announce **"Stage Complete: Implementation"**
4. **Thread entry (if `${output_dir}/thread.md` exists):** Append one entry:
   ```
   ## <Agent> (Writer) — YYYY-MM-DD HH:MM
   Stage: Implementation complete.
   Tasks done: [N/N]. Final build: PASS.
   Files changed: [brief list or count].
   Commits: [SHAs or count].
   For reviewer: [one sentence on what to focus on].
   Next: [see Reviewer assessment below]
   ```
4. **Reviewer assessment:** Read `solo` from `workflow/.active-workflow.md`.
   - **Solo mode (`solo: true`):** Set `Next:` to `User — approve, then run review (Gate D)`. No Reviewer involvement.
   - **Non-solo mode:** Briefly assess whether the diff warrants independent review before Gate D — large diff, security/data paths touched, complex logic introduced. If yes, set `Next:` to `Reviewer — run independent-review on diff (artifact=diff, target=origin/main...HEAD)`. In manual mode, end with the Reviewer hand-off block in `.github/skills/team-kickoff/SKILL.md`; in tmux mode, validate and send the handoff after appending the thread entry. After findings are fixed, the Reviewer runs Gate D (`run review`) once. If the diff is small and low-risk, set `Next:` to `User — approve, then run review (Gate D)`.
5. Produce the exact next command:

```
@Reviewer
#read .github/prompts/workflow-review.prompt.md
run review
```
5. STOP and wait for human to invoke the Reviewer.
