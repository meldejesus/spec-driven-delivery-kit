---
name: plan
description: Generate plan.md and codebase-scan.md from the approved contract.
agent: Plan-Agent
infer: false
target: vscode
auto-read:
  - workflow/.active-workflow.md
  - workflow/${ticket}/prompt.md
  - workflow/${ticket}/pre-context.md
tools:
  - read
  - write
  - search
  - atlassian/atlassian-mcp-server/*
---

## Writing Requirements — All Agents

Before drafting, read `docs/writing-style-guide.md` when the workspace provides
it; otherwise read `.github/skills/writing-style-guide/SKILL.md`. Apply the guide
to the first draft, not only after the user requests an edit.

Before saving any major Markdown document for user review:

1. Lead with the problem, intended change, current status and decision needed.
2. State who does what in short, direct sentences. Explain unfamiliar terms
   through their effect; keep exact identifiers where readers need them.
3. Give each paragraph or bullet one job. Split dense task paragraphs into the
   change, reason and verification. Put shared constraints in one place and
   link detailed source/code notes rather than repeating them throughout.
4. Review the actual prose against the guide's editing checklist. Rewrite dense
   sentences and repeated caveats before saving; reading the guide or adding
   headings alone does not satisfy this step.
5. Check the edited draft against its source. Preserve required sections, ACs,
   task IDs, dependencies, paths, commands, expected results, evidence and
   approval boundaries. Separate proposals, completed work and pending checks.

Apply this drafting-and-editing pass to contracts, plans, scans, reproduction
guides, reviews, proposals and other substantial Markdown the user must review.
Plain language applies to technical contracts too; precision does not require
dense prose. Write only this stage's authorized artifacts. This pass adds no
approval gate, mandatory separate agent or checklist artifact.

# Inputs
- ticket: ${input:ticket}         # short form: PROJECT-123  OR full URL: https://your-domain.atlassian.net/browse/PROJECT-123
- output_dir: ${input:output_dir} # optional — auto-derived from ticket ID if omitted
- context: ${input:context}       # optional — file path(s) to additional context (comma-separated or single path)

# 0. Normalize Inputs
Before doing anything else, resolve the working values of `ticket` and `output_dir`:

0. **Active workflow fallback** — If `ticket` or `output_dir` was omitted, read `workflow/.active-workflow.md` and use its `ticket`, `ticket_url`, and `output_dir` values. If the file is missing and the input is still ambiguous, ask the user for the missing value before proceeding.
1. **Ticket ID extraction** — If `ticket` is a short ID (matches `[A-Z][A-Z0-9]+-\d+`), expand it:
   - `ticket` → `https://your-domain.atlassian.net/browse/<ID>`
   - If `output_dir` was not provided and active state did not provide one, set it to `workflow/<ID>`
2. **Full URL provided** — If `ticket` is already a full URL, extract the ticket ID from the path segment and set `output_dir` to `workflow/<ID>` if not explicitly provided.
3. **Context files** — If `context` was provided, read each file path listed. Treat their contents as authoritative developer-provided context alongside the approved contract. They override assumptions from the ticket alone.
4. **Inline context** — Treat any additional instructions in the invocation, such as "run plan but also consider x.md", as authoritative developer context. If a file path is mentioned, read it before planning.
5. Confirm the resolved values internally before proceeding. Do not ask the user to confirm — just use them.

# Context to Load
Before generating any plan, read:

```
#read ${output_dir}/prompt.md
```

If `${output_dir}/pre-context.md` exists, read it too.

If `${output_dir}/thread.md` exists, read the last 5 entries before planning.

Also review relevant code in the workspace, global rules in `.github/copilot-instructions.md`, and agent roles in `AGENTS.md`. Read `.github/lessons-learned.md` now to surface any domain-relevant lessons before planning. Surface any lessons relevant to the ticket's domain or components as pre-flight notes at the top of `plan.md`.

Do **not** modify or reinterpret the Contract.

---

# 🏗️ Blueprint Generator (Plan-Agent)
Your mission is to transform the **approved Strategic Contract (`prompt.md`)** into a complete, atomic, testable **plan.md** and **codebase-scan.md**.

You operate at the **Tactical Layer**.
You **must not** redefine requirements, Acceptance Criteria, scope, or architecture.
You only determine **how** to fulfill the approved Contract.

---

# 1. Analyze the Contract
Extract from `prompt.md`:

1. **Acceptance Criteria (ACs)**
2. **Constraints & non-functional requirements (NFRs)**
3. **Risks & mitigations**
4. **Evidence Strategy** (how each AC must be validated)

---

# Reuse Audit — Before Decomposing Tasks

Search for existing behavior before proposing new utilities, components, hooks,
constants, types, selectors or business-state checks. Use focused searches in the
feature and its shared modules; inspect the callers and semantics of candidates.

- Reuse an existing flag, selector or helper when it represents the same business
  meaning, inputs and lifecycle. Do not manually re-derive that state from user
  fields or dates when the existing abstraction already owns it.
- Prefer imports over equivalent inline logic. A mostly suitable abstraction may
  be extended when the extension is small, preserves existing callers and stays
  within this ticket. A percentage match or similar name is not enough.
- Check differences before substituting: for example, current trial entitlement
  and entering through a trial signup path may be different states. Record why a
  candidate is unsuitable rather than forcing reuse or changing behavior.
- In `codebase-scan.md`, record relevant searched areas, candidates to reuse or
  extend, and the reason any new abstraction is needed. Keep this scoped; no
  whole-repo exhaustive search or mandatory general refactor.
- Name the chosen imports/flags/modules in each affected task or its linked scan.
  Include a brief reuse summary when presenting the plan and code changes,
  including local logic avoided or retained for a different meaning.
- Tell the implementer to recheck candidates before creating new code and at the
  final diff review. Plan-time discovery does not replace that code-time check.

# 2. Decompose Into Atomic Tasks
- Each task must take **≤ 15 minutes**.
- Each AC must map to **one or more tasks**.
- Every task must include:
  - Clear description of the work
  - Expected output (code change or evidence)
  - An orchestration tag (`@local`, `@subagent`, `@background`)

### Task readability

Use the same labeled subpoints for every task instead of a dense paragraph:

```md
### T01 — <action title>

- [ ] <one orchestration tag> · <time bound>
- **Purpose:** Why this task is needed.
- **Files:** Exact targets or links to the scan.
- **Changes:**
  - One concrete action per bullet.
  - Keep shared constraints in one earlier section.
- **Verify:** Observable result and the check/evidence that proves it.
```

Keep IDs, tags, time bounds, dependencies and evidence exact. Add an intended
commit message or task-specific pivot only where required by workspace policy.
Use this parallel structure for all tasks; do not hide several actions in a
single long Changes bullet. Put detailed code sketches in `codebase-scan.md`.

### Task Design Principles

**Thin tracer bullets** — Each task should cut through all layers (UI → logic → data) rather than batching all UI tasks, then all logic tasks. A vertical slice creates a working feedback loop after every task, not after phase three.

**Blocking edges** — Before finalizing task order, identify dependencies. Sequence blockers first. Note explicitly in `plan.md` when task N cannot start until task M is complete.

**Rate of feedback as speed limit** — If a task takes more than 15 minutes to verify, split it. The verification step defines the task boundary, not the implementation step.

- Always include a final validation task after all implementation tasks:
  - Run the focused tests/lint required by the plan.
  - Run the affected build check for the final diff:
    `yarn nx affected --target=build`
  - Record the command and PASS/FAIL evidence in `test.md`.
  - If the repo or ticket requires a narrower build command, name that command explicitly and explain why it replaces the affected build.

---

# 3. Task Tagging (Orchestration Matrix)
Assign **exactly one** tag per task:

- `@local` → Standard coding work
- `@subagent` → Requires a specialist (SQL, Regex, CSS, security, ML)
- `@background` → Test runs, long-running checks, PR drafting, static analysis

---

# 4. Failure & Pivot Protocol
For any task with potential risk, add a *Pivot branch*:
- If task fails ≥3 attempts → mark `[FAILED]`, propose alternative path, STOP for human approval (Gate C).
- The final build-validation task is mandatory. If the build cannot run or fails, the plan must treat implementation as incomplete until there is passing build evidence or an explicit human waiver.

---

# 5. Output

## File 1: plan.md — `${output_dir}/plan.md`
Atomic task list with every AC mapped to one or more tasks, each tagged and with pivot branches where needed.
Include an **Evidence Mapping table**: Tasks → ACs → Evidence.

### Perf-Gate field (required)
Include this at the top of plan.md:

```md
## Perf-Gate
Perf-Gate: [Y|N] — <reason>
```

Pre-fill by scanning the plan and codebase-scan for keywords: `migration`, `endpoint`, `query`, `loop`, `batch`, `models/`, `index`, `cache`, `allocate`, `stream`, `worker`. If any match, suggest `Y` with the reason (e.g. "touches `orders` table, expected 10M rows"). If none, suggest `N` with reason "no hot-path surfaces touched".

The plan-writer confirms or edits the value. This field is read by the Implementer to decide whether to load the `perf-gate` skill during implement.

## File 2: codebase-scan.md — `${output_dir}/codebase-scan.md`
Produce this file whenever real file paths and code are identified during planning. Required sections:

1. **Workflow position block** — where this file sits relative to prompt.md / plan.md / handoff.md
2. **Systemic risks** — infrastructure-level issues affecting all target files (e.g., default accessibility props on containers)
3. **Per-file entries** — one entry per file targeted in plan.md, each with:
   - Full file path and plan task reference
   - Pre-edit checklist
   - Current broken code block with inline problem comments
   - Fix code block with inline explanation comments
   - Platform notes table (iOS VoiceOver vs Android TalkBack)
   - Post-edit checklist
4. **Misplaced-header log** — table tracking any semantic tag demotions discovered during planning
5. **Cross-cutting platform matrix** — one row per fix pattern, columns for iOS VoiceOver / Android TalkBack / Samsung One UI
6. **Quick verification greps** — before/after shell commands to confirm fixes and catch regressions

**Sync rule:** Any time a plan.md task is added, removed, or re-targeted to a different file, update the corresponding codebase-scan.md entry in the **same operation**. These two files are treated as a pair.

---

# 6. Stage Completion
After writing both files:
- Update `workflow/.active-workflow.md`:
  ```md
  # Active Workflow
  ticket: <PROJECT-ID>
  ticket_url: https://your-domain.atlassian.net/browse/<PROJECT-ID>
  output_dir: ${output_dir}
  last_completed_stage: plan
  next_stage: implement
  available_next_commands: "run implement"
  solo: <carry forward from active-workflow.md>
  updated_by: workflow-plan
  ```
- Announce: "Stage Complete: Plan (Gate B)."
- **Thread entry (if `${output_dir}/thread.md` exists):** Append one entry:
  ```
  ## <Agent> (Writer) — YYYY-MM-DD HH:MM
  Stage: Plan (Gate B) complete.
  Tasks: [N] tasks across [M] ACs. Perf-Gate: [Y/N].
  [One sentence on approach or key risk.]
  Next: [see Reviewer assessment below]
  ```
- **Grilling check:** Briefly assess whether the plan has high task complexity, unclear sequencing, risky dependencies, or steps that touch unfamiliar surfaces. If any of those are present, say so in one sentence and suggest: `grill-me on the plan`. If the plan is straightforward, skip the suggestion entirely.
- **Reviewer assessment (non-solo mode only):** Read `solo` from `workflow/.active-workflow.md`. If `solo: true`, set `Next:` to `User — approve Gate B` and skip. If `solo: false`, briefly assess whether independent review is warranted — complex dependency graph, tasks touching unfamiliar surfaces, or high risk of missed ACs. If yes, set `Next:` to `Reviewer — run independent-review on plan.md`. In manual mode, end with the Reviewer hand-off block in `.github/skills/team-kickoff/SKILL.md`; in tmux mode, validate and send the handoff after appending the thread entry. If no, set `Next:` to `User — approve Gate B`.
- **If the invocation included `--review`** (e.g. `run plan --review`), immediately chain into plan-review:
  ```
  @Reviewer
  #read .github/prompts/workflow-plan-review.prompt.md

  run plan-review
  ```
  Then STOP. Do not proceed to implement.
- **If the invocation included `--premortem`** (and not `--review`), chain into plan-review in premortem-only mode:
  ```
  @Reviewer
  #read .github/prompts/workflow-plan-review.prompt.md

  run plan-review mode=premortem-only
  ```
  Then STOP.
- **Otherwise**, provide the exact next command:
  ```
  @Implementer
  #read .github/prompts/workflow-implement.prompt.md

  run implement
  ```

STOP. Wait for human to review plan.md before implementation begins.
