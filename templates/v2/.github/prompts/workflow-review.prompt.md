---
name: workflow-review
description: Run Gate D review for a ticket using contract, plan, evidence, and the current diff.
tools: [read, agent, write, terminal, search]
agent: Reviewer
auto-read:
  - workflow/${ticket}/.state.md
  - workflow/.active-workflow.md
  - workflow/${ticket}/prompt.md
  - workflow/${ticket}/plan.md
  - workflow/${ticket}/test.md
  - .github/policies/relay.md
  - .github/policies/stage-gates.md
---

# Relay acknowledgment (tmux mode only)

If this session was initiated by a relay handoff (the opening message contains
"Relay handoff"), run `python3 scripts/relay/relay.py --workspace . ack --id <id>`
as the first action before anything else.

# Stage Entry Check

If `ticket` provided: read `workflow/<ticket>/.state.md` if exists; fall back
to `.active-workflow.md`. Check `next_stage == review`.

If no `ticket`: read `workflow/.active-workflow.md` → `active_ticket` → read
that ticket's `.state.md`. Check `next_stage == review`.

Report mismatch: "workflow/<ticket>/.state.md shows next_stage: <value>."

# Inputs

- ticket: ${input:ticket}
- output_dir: ${input:output_dir}
- context: ${input:context}

# 0. Resolve Inputs

Read from `workflow/<ticket>/.state.md` (fallback: `workflow/.active-workflow.md`) for omitted values. Read context files and inline context. Read the last 40 lines of `${output_dir}/handoff.md` and `${output_dir}/test.md` (use `offset`).

# Context to Load

Read `${output_dir}/prompt.md`, `${output_dir}/plan.md`, `${output_dir}/handoff.md`, `${output_dir}/test.md`. Read `${output_dir}/pre-context.md` and last 5 thread entries if they exist. Apply the writing guide from `.github/skills/writing-style-guide/SKILL.md`.

# Diff, Build, and Quality Gates

Run if terminal available:
```
git fetch origin
git log --oneline origin/main...HEAD
git diff --name-status origin/main...HEAD
git diff origin/main...HEAD
yarn nx affected --target=build
yarn nx lint
yarn nx affected:test
```

**Final build gate (blocking):** Check test.md for a passing `### Final build validation` entry. If missing, stale, or failed: Decision = REQUEST CHANGES with "Evidence Required." If terminal available, rerun the build; failures block approval. If terminal unavailable, note it.

If terminal unavailable: skip execution steps and note: "Terminal unavailable — build, lint, test checks not rerun."

# Review Rules

See `.github/policies/stage-gates.md` for Gate D conditions. Additionally:
- A BLOCKER must cite an AC, NFR, or a concrete failing case.
- Validate AC coverage end-to-end (Contract → Plan → test.md evidence).
- Each finding must reference `file:path:line` and tag the AC or NFR.
- AC without test.md evidence → "Evidence Required" finding → REQUEST CHANGES.
- Security/perf/observability regressions → SHOULD FIX.
- Scope: diff only; no broad refactors unless correctness or security requires it.

# Deliverables

1. **Decision:** APPROVE or REQUEST CHANGES (one sentence why).
2. **Summary:** 3–6 bullets covering what the diff does and what was verified.
3. **Findings:** severity-rated (BLOCKER / SHOULD FIX / NICE TO HAVE), each with `file:line`, AC/NFR tag, and fix guidance. Skip section if none.
4. **Follow-ups:** optional — work warranted but out of scope for this PR.
5. **Review metadata:** files changed, affected tests, rollback risk.
6. **Pull request synthesis** (write to `${output_dir}/pull-request.md`): plain-language PR description structured as:
   - `# <ticket> Pull Request`
   - `## The problem` — what was broken/risky, in human terms
   - `## The update` — 5–8 bullets, broad to specific
   - `## How to test` — 3–4 reviewer-friendly flows with expected results
   - `## PR title` — conventional-commit line (`<type>(<scope>): <what>`, ≤72 chars)
7. **Promotions:** candidates for `lessons-learned.md` or `copilot-instructions.md`.

# End State

**Write guard:** Read `last_completed_stage` from `workflow/<ticket>/.state.md`.
If already `review`, skip. Otherwise write to `workflow/<ticket>/.state.md`:

```
last_completed_stage: review
next_stage: closeout
available_next_commands: "run closeout"
updated_by: workflow-review
```

Update `workflow/.active-workflow.md` pointer: `active_ticket: <ticket>`,
`state_file: workflow/<ticket>/.state.md`, `updated_at: <ISO8601>`.

**Thread append:** Append to `workflow/<ticket>/thread.md`:
```
## <Agent> (Reviewer) — YYYY-MM-DD HH:MM
Stage: Review (Gate D) complete. Decision: [APPROVE / REQUEST CHANGES].
[Numbered findings with file:line and severity. Otherwise: "No findings."]
Next: User — approve Gate D, then run closeout
```
If REQUEST CHANGES with auto-fixable in-scope findings: set `Next: Writer — fix the listed findings`.

**Relay return handoff (tmux mode only):** Read `Mode` from thread.md relay
configuration. If `Mode: tmux`, follow the return handoff steps in
`.github/policies/relay.md` (enqueue with `--role Writer`). If `Mode: manual`, skip.

Announce: "Stage Complete: Review (Gate D)."

Provide next steps:
```
@Architect
#read .github/prompts/workflow-closeout.prompt.md
run closeout
```

STOP. Wait for human approval.
