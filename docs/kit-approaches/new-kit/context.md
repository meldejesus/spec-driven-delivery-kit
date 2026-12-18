---
title: New delivery kit with selective context and multi-agent execution
approach: A01
job: new-kit
status: concept
created: 2026-11-10
---

# New delivery kit with selective context and multi-agent execution

Build a new small orchestration core, preserving the current kit's useful
workflow and selectively migrating its best prompts, skills and agent roles.
This is a successor kit, distinct from the stopped local coordinator and from
the separate job of improving the current kit as a fallback.

Source: the user's November 10 proposal and discussion. This file captures the
idea; it is not a Strategic Contract, implementation plan or Gate A approval.

## Goals and retained behavior

- Reduce unnecessary model input/output, repeated document updates and review churn.
- Produce organized, readable Markdown with one authoritative home per fact.
- Preserve Contract → human approval → Plan → human approval → Implement →
  Review → human approval → Closeout, including current review guardrails.
- Support multiple Claude/Copilot/Codex participants with user-assigned roles.
  Multiple participants need not run concurrently.
- Retain human choice of accepted findings, focused commits, verification evidence
  and explicit decisions at checkpoints. A runtime cannot approve its own scope.

## Proposed core

| Part | Responsibility |
|---|---|
| Workflow engine | Validate stage/task transitions, approvals, bounds and permitted next actions |
| Context builder | Assemble applicable policies, current task, relevant requirements/dependencies, source and evidence; load more on demand |
| Agent adapters | Invoke supported vendor interfaces, associate roles/sessions/results, enforce verified permissions and report unsupported capabilities |
| Durable runtime store | Record assignments, versions, validated results, decisions and interrupted execution |
| Markdown views | Present current plan/progress/evidence/history without making agents restate each fact in several documents |
| Selected existing assets | Preserve valuable specialist behavior without copying every legacy prompt and assumption |

Approved requirements/plan content remains authoritative input. Runtime state
records execution. Generated views and agent checklists cannot rewrite approvals.
Use deterministic code for indexing, routing and routine state/view updates;
invoke models for substantive analysis, implementation and review.

A compact handoff includes task/participant/recipient, version, outcome, summary,
verification references, blockers and next action. Validate it before advancing.
Keep runtime records separate from the development journal used to build the kit.

## Token-efficiency hypothesis

Measure savings from less repeated context, fewer full rewrites, concise results,
task-scoped reads and fewer unnecessary model calls. YAML, tables or Redis do
not by themselves guarantee fewer tokens. Preserve relevant global constraints
and dependencies; omitted context can create expensive rework.

Treat 50–60% fewer tokens as an experimental target, not an established result.
Compare equivalent work and quality gates; report input/output/cached tokens,
calls, retries, cost where available, and verification/review quality separately.
No benchmark or paid model experiment has been run for this idea.

## Transport and execution choices

Event-driven means react to validated task/result/decision events; it does not
require a broker or a model call for every file change. A local engine/store can
serve sequential work. Independently started workers may later justify a durable
message transport such as Redis Streams, with acknowledgment/recovery and
duplicate handling. Redis does not reduce the size of content sent to a model.

A queue or session ID alone does not start an idle chat. Verify supported
invocation/delivery and role protection per adapter. Do not claim automatic
continuation of existing sessions merely because an event was published.

Vectors, semantic answer caches, Redis, parallel workers and model routing are
optional mechanisms to justify through measured need. They are not prerequisites
for the new-kit idea. No blanket permission bypass or silent replacement of
write prevention with change detection.

## Migration and two-kit boundary

Salvage the current kit's strongest workflows, prompts, skills, agent roles,
guardrails and lessons by behavior. Inspect their input/output dependencies
before moving them; remove duplicate instructions without dropping obligations.

The current kit remains independently usable as Job B's fallback. Give each kit
an explicit source/install entry point so users know which rules apply. Shared
assets need a deliberate versioning boundary; do not mix competing kits' active
instructions in a project. Exact locations and languages are undecided.

Use the [comparison register](../index.md#decisions-for-this-comparison) for open
choices. This concept is the likely new-kit direction, not approval to build it.
