---
name: workflow-closeout
description: Post-review closeout: write the education overview, extract promotion candidates, and close the ticket.
agent: Architect
tools: [read, write, edit, search, agent]
auto-read:
  - workflow/${ticket}/.state.md
  - workflow/.active-workflow.md
  - workflow/BACKLOG.md
  - workflow/${ticket}/handoff.md
  - workflow/${ticket}/test.md
  - workflow/${ticket}/pull-request.md
  - .github/policies/relay.md
---

# Stage Entry Check

If `ticket` provided: read `workflow/<ticket>/.state.md` if exists; fall back to
`.active-workflow.md`. Check `next_stage == closeout`.

If no `ticket`: read `workflow/.active-workflow.md` → `active_ticket` → read
that ticket's `.state.md`. Check `next_stage == closeout`.

Report mismatch: "workflow/<ticket>/.state.md shows next_stage: <value>."

# Inputs

- ticket: ${input:ticket}
- output_dir: ${input:output_dir}
- context: ${input:context}

# 0. Resolve Paths

Read from `workflow/.active-workflow.md` for omitted values. Read context files and inline context. The Writer runs closeout (not the Reviewer).

# Context to Load

Read: `${output_dir}/prompt.md`, `${output_dir}/plan.md`, `${output_dir}/handoff.md`, `${output_dir}/test.md`, `${output_dir}/pull-request.md`. Read the last 5 thread entries if thread.md exists. Read `.github/lessons-learned.md` and `.github/copilot-instructions.md`. Apply the writing guide from `.github/skills/writing-style-guide/SKILL.md`.

# Stage 1 — Education

Write a task-local mentoring walkthrough to `${output_dir}/overview.md`. Follow `.github/prompts/workflow-educate.prompt.md` and `.github/agents/educator.agent.md`:

- Explain implementation in broad-to-minor dependency order (source-of-truth → adapters → consumers → analytics).
- Focus on touched runtime files; skip tests and type-only files unless necessary for understanding.
- Answer likely developer questions inline; replace uncertainty with direct answers from the code.
- Reference code points as `path/to/file.ts:LINE — functionName()`.
- Use only real snippets from the workspace.
- Keep overview.md concise and scan-friendly.

If overview.md exists, replace its body. Otherwise create it.

Do not stop after education. Continue to Stage 2.

# Stage 2 — Promotion

Extract project-wide lessons using handoff.md, pull-request.md, overview.md, lessons-learned.md, and copilot-instructions.md.

**Promotion criteria:** A lesson is promotable only if it:
- Applies to all contributors, not just this ticket.
- Improves coding, documentation, security, reliability, accessibility, testing, or consistency.
- Does not reference ticket-scoped mechanics (plan.md, prompt.md, handoff.md).
- Is durable enough to help future tickets.

Write to `${output_dir}/lessons-learned.md`:
1. Promotion candidates with rationale.
2. Minimal proposed patch for `.github/lessons-learned.md`.
3. Optional proposed patch for `.github/copilot-instructions.md`.
4. Recommendation: apply, defer, or skip each.

**Approval gate:** Stop before modifying any global files. Ask the human to approve, revise, or skip the promotion patch.

- **Approved + write permission:** append to `.github/lessons-learned.md`; apply copilot-instructions.md edits if any.
- **Approved + no write permission:** leave patch in `${output_dir}/lessons-learned.md`; tell the user it is ready to apply with a write-enabled agent.
- **Skipped:** leave overview.md and lessons-learned.md in place.

# Stage 3 — Queue Advance

#read .github/prompts/workflow-queue-advance.prompt.md

# End State

**Write guard:** Read `last_completed_stage` from `workflow/<ticket>/.state.md`.
If already `closeout`, skip. Otherwise write to `workflow/<ticket>/.state.md`:

```
last_completed_stage: closeout
next_stage: push-pr
available_next_commands: "push branch → open PR → run sonar pr_number=<N>"
updated_by: workflow-closeout
```

Update `workflow/.active-workflow.md` pointer: `active_ticket: <ticket>`,
`state_file: workflow/<ticket>/.state.md`, `updated_at: <ISO8601>`.

**Session deregister:** Remove this ticket's line from `workflow/.sessions.md`.

**Thread append:** Append to `workflow/<ticket>/thread.md`:
```
## <Agent> (Writer) — YYYY-MM-DD HH:MM
Stage: Closeout complete.
Lessons extracted: [N]. Promotions proposed: [Y/N].
Next: User — push branch, open PR, run sonar
```

**Backlog handoff:** Append to `## Handoff` in `workflow/BACKLOG.md` (newest first):
```
<ISO8601-date>  <ticket>  closeout  Lessons: [N]. Push branch + PR when ready.
```

Announce: "Stage Complete: Closeout (Gate E)."

Provide next steps:
```
Push the branch, open a PR using ${output_dir}/pull-request.md, and wait for CI.

After CI finishes and PR number is known:
#read .github/prompts/workflow-sonar.prompt.md
ticket=${ticket}
pr_number=<PR_NUMBER>
```

STOP.
