---
policy: stage-gates
version: v2
---

# Stage Gates Policy

Each gate is a checkpoint. A stage is complete only when all conditions below
are true and the User has approved.

## Gate A — Contract

1. `workflow/<ticket>/prompt.md` exists with all required sections (§3.1–§3.9).
2. `workflow/<ticket>/reproduce.md` exists.
3. `workflow/<ticket>/index.md` exists.
4. `workflow/.active-workflow.md` shows `last_completed_stage: contract`.
5. Approved by: User.

## Gate B — Plan

1. `workflow/<ticket>/plan.md` exists with all ACs mapped to tasks.
2. `workflow/<ticket>/codebase-scan.md` exists.
3. `workflow/.active-workflow.md` shows `last_completed_stage: plan`.
4. Approved by: User.

## Gate C — Implement

1. All plan tasks marked `[x]` complete.
2. `workflow/<ticket>/test.md` has a PASS or documented-gap entry for each AC.
3. `workflow/<ticket>/handoff.md` is current.
4. `workflow/.active-workflow.md` shows `last_completed_stage: implement`.
5. Approved by: User.

## Gate D — Review

1. `workflow/<ticket>/review.md` exists with structured findings.
2. All BLOCKER findings resolved or explicitly waived with user approval.
3. `workflow/.active-workflow.md` shows `last_completed_stage: review`.
4. Approved by: User.

## Gate E — Closeout

1. `workflow/<ticket>/overview.md` exists.
2. `lessons-learned.md` updated with promotion candidates.
3. `workflow/.active-workflow.md` shows `last_completed_stage: closeout`.
4. Approved by: User.
