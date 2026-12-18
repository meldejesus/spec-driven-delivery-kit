---
title: Reduce overhead in the existing kit
approach: A02
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Reduce overhead in the existing kit

**Progression:** Applies across the progression; token-efficiency work is not a mandatory separate coordination level. See the [ordered versions](progression.md).

**What changes:** revise current prompt loading and document requirements while
preserving the installed workflow and valued assets. Use focused patches,
task-scoped reads, compact current state and generated mechanical summaries.

**Reuse:** existing stages, approval gates, skills, roles and review guardrails.
This is an update to the current kit, not the new A01 runtime.

**Evidence:** the November 10 discussion and local prompt inspection identified
multiple required document reads and repeated plan/handoff/evidence updates.
No token benchmark establishes a savings percentage.

**Tradeoff:** likely less migration than a whole new core, but excessive
compatibility requirements can preserve old duplication. Keep a single authority
for each fact without dropping required evidence or permission boundaries.

**Relation:** can accompany A03/A04 or another selected fallback. It addresses
token overhead; it does not by itself deliver assignments to agents.

Source examples:
[implementation prompt](../../../.github/prompts/workflow-implement.prompt.md),
[implementer role](../../../.github/agents/implementer.agent.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
