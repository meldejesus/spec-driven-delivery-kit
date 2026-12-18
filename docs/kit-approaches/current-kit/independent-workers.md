---
title: Independent workers and a durable message broker
approach: A07
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Independent workers and a durable message broker

**Progression:** Covers progression level 7: independent workers/broker transport are an optional later architecture. See the [ordered versions](progression.md).

**What changes:** independent terminal workers receive routed durable messages;
adapters invoke an agent or use a supported delivery interface, then publish
validated results. Redis is one candidate transport, not the workflow itself.

**Reuse:** existing kit roles/prompts, task identities and selected handoff rules.
This can extend the current kit or become a later component of A01.

**Evidence:** original Redis sketches and the November 10 pasted design discuss
this possibility. No broker/worker protocol has been validated for this task.

**Tradeoff:** adds broker lifecycle, persistence policy, acknowledgments, replay,
routing, duplicates, ownership and recovery. A destructive pop or a delivered
message is not proof that work completed. Pub/Sub alone does not provide durable
handoff history. Keep application Redis separate unless explicitly selected.

**Token effect:** fewer model invocations or smaller supplied context may help;
replacing file reads with Redis does not shrink identical model input. Idle
workers still use process/connection resources, even without model calls.

**Relation:** useful only if independently running workers/concurrency are
actually needed; not a prerequisite for an efficient kit or a two-role relay.

Source: [Redis/loop notes](../../LOCAL-AGENT-COORDINATOR/z-orchestrator-notes/z-orchestrator-notes.md).
The pasted broad design is captured conceptually in [A01](../new-kit/context.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
