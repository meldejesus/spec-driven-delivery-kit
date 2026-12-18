---
title: Shared progress and cooperative file coordinator
approach: A06
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Shared progress and cooperative file coordinator

**Progression:** Supplies record ideas for level 2 and broader coordination for level 6; the full coordinator is not required for early levels. See the [ordered versions](progression.md).

**What changes:** independently identified participants inspect shared tasks,
claim files atomically, report progress and exchange versioned review submissions.
Different files may have different owners. Roles, assignments and editing
ownership remain separate.

**Reuse:** current kit stages and terminal sessions. Scripts expose text/JSON
state, waits, events and local user alerts without model calls on every check.

**Evidence:** this was the original local-ticket direction, preserved through
later reviews and journal history. No local implementation is established.

**Tradeoff:** supports richer independent collaboration but introduces path
identity, stale ownership, authorization, interrupted writes and version/review
recovery work. Cooperative locks do not intercept arbitrary filesystem writes.
Elapsed time alone cannot prove a writer stopped.

**Relation:** state/ownership does not automatically resume an idle chat. A04,
A05 or A07 would add a distinct delivery/execution layer. A06 does not replace
the workflow kit or inherently reduce model context volume.

Sources: [historical journal](../../LOCAL-AGENT-COORDINATOR/handoff-history-2026-11-05.md),
[old candidate comparison](../../LOCAL-AGENT-COORDINATOR/alternatives-comparison.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
