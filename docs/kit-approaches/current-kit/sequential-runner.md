---
title: Managed sequential agent runner
approach: A05
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Managed sequential agent runner

**Progression:** Covers progression level 5: managed turns are an alternative to delivering into existing sessions. See the [ordered versions](progression.md).

**What changes:** a controller starts a fresh supported headless agent turn,
validates/persists its result, and starts the next permitted turn. It controls
a sequence of processes rather than delivering prompts to existing chats.

**Reuse:** stage prompts, roles, task identifiers, review constraints and focused
verification. Keep user approval of review findings before implementation work.
The notes' unconditional coder/reviewer loop is not a complete approved protocol.

**Evidence:** the stopped contract grew into this design, including R01–R14,
child evidence, pause/resume, versions, permissions and ticket views. None of
that establishes a working runner or vendor/role compatibility.

**Tradeoff:** clearer control of launch/results than terminal typing, but more
adapter, permission, cancellation and crash-recovery work. This is a component
around the current kit, not necessarily a complete successor kit.

**Relation:** could supply orchestration ideas to A01. Job B should select only
the needed subset rather than treating every old criterion as mandatory.

Sources: [stopped contract](../../LOCAL-AGENT-COORDINATOR/prompt.md),
[reconciliation](../../LOCAL-AGENT-COORDINATOR/reconciliation.md),
[loop sketches](../../LOCAL-AGENT-COORDINATOR/z-orchestrator-notes/z-orchestrator-notes.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
