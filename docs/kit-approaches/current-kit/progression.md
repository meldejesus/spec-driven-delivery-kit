---
title: Current-kit revision progression
job: current-kit-fallback
status: proposed-progression
created: 2026-11-10
---

# Current-kit revision progression

Keep the current delivery workflow, valued skills and agent roles. Start with
thread.md integration, then choose how much coordination to add. Level 1 is the
foundation, not a decision to discard the more sophisticated approaches.

The numbers order increasing capability and typical implementation scope, not
approved releases or executable tasks. Each useful level can be a stopping point.
Levels 1–4 describe an evolution around existing sessions. Level 5 changes how
turns are launched; levels 6–7 are broader coordination options, not mandatory
prerequisites for making the basic relay useful.

## Ordered capabilities

| Level | Proposed version | What it adds | What remains manual or conditional | Existing approach |
|---|---|---|---|---|
| 1 | Thread built into the kit | Template, user-assigned roles, stage/handoff reads, concise appended results and Next action | User says “your turn” and chooses accepted findings. No helper required. | [A03](manual-relay.md) |
| 2 | Structured, checkable handoffs | Consistent task/author/recipient/outcome/version/evidence references; small checks for malformed or incomplete entries; compact view of the latest turn | User still delivers turns. Recorded versions/checks alone do not enforce reviewer isolation or prove completion. | A03 plus selected record/validation ideas from [A06](shared-state-coordinator.md) |
| 3 | User alerts and visible progress | A small helper shows who acts next and sends local alerts for Next: User, blockers and checkpoints, avoiding normal duplicate alerts | Agent-to-agent turn delivery remains manual. Local desktop delivery needs verification and a visible fallback. | Notification portion of [A04](relay-helper.md) |
| 4 | Automatic delivery to eligible existing sessions | Route “your turn” to the intended participant after a valid handoff; stop at user decisions; track pending/delivered turns and bound retries | Requires verified recipient identity, ready/busy state and a supported delivery mechanism. A send does not prove the agent ran or completed work. | Delivery portion of A04 |
| 5 | Bounded managed sequential runs | A controller launches supported headless turns, validates results, records exact versions, and handles cancellation, limits and explicit recovery | Alternative to existing-session delivery. Changes the operator/session experience and requires real adapter/permission evidence. | [A05](sequential-runner.md) |
| 6 | Broader participant and ticket coordination | Multiple assigned participants, shared progress, task/review state and file ownership where independent editors require it; ticket views | Can remain sequential per target. More participants or windows do not imply safe concurrent writes. Use only the needed ownership machinery. | [A06](shared-state-coordinator.md) plus [terminal views](../components/ticket-terminal-views.md) |
| 7 | Independent workers with durable messaging | Independently started/restarted workers, routed queues, acknowledgment/replay and explicit concurrency/resource policy | More operational work. Redis is optional; a broker cannot by itself start idle chats or make edits safe. | [A07](independent-workers.md) |

## Branches and reusable improvements

- Levels 2 and 3 can be added independently; alerts need an identifiable event,
  not every feature of a large shared-state coordinator.
- Level 4 keeps existing sessions. Level 5 instead owns process launch and
  completion. They are alternative execution modes, not a requirement to build
  fragile terminal injection and then replace it.
- Level 6 can use level 4 or level 5. Multiple tickets in distinct worktrees are
  allowed by recorded user direction; shared Git metadata and resource bounds
  still need care. Independent workers in level 7 need not have a central launcher.
- [A02 document/prompt simplification](leaner-kit.md) can improve any level.
  Lower model overhead should be measured, not inferred from the level number.
- tmux may provide ticket/participant navigation at several levels. Proposed
  tmux input delivery belongs to level 4 and needs separate validation.
- [A08 plugin integration](plugin-integration.md) remains parked historical
  material. [A09 reuse](existing-coordinator-reuse.md) is an implementation choice
  to assess for a selected level, not another required level.
- The [new-kit concept](../new-kit/context.md) remains Job A, a separate new core
  with selective context and asset migration. It is not automatically “level 8”
  of this current-kit revision.

## Guarantees to keep explicit

Human stage approvals, user-selected review fixes, two-round review limits and
preservation of earlier accepted fixes apply throughout. Automated handoff must
stop where a user decision is required; it does not authorize autonomous fixes.

Thread rules and cooperative file claims are not enforced reviewer write
prevention. Version comparison detects net changes and may miss reverted writes.
Any later level promising actual protection must verify its boundary per role/
adapter; a weaker guarantee must be explicitly selected, not silently substituted.

Keep authoritative contract/plan/evidence separate from discussion and generated
progress views. Do not make each added level require another full model-written
copy of the same state. No level revives the stopped coordinator contract.

Use D2/D3 in the [comparison register](../index.md#decisions-for-this-comparison)
to choose the next scope and session mode. This document preserves the options;
it does not approve all seven levels, start a build, or promise automatic delivery.
