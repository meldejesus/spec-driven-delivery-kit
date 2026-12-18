---
title: Small handoff and user-alert helper
approach: A04
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Small handoff and user-alert helper

**Progression:** Covers progression levels 3–4: user alerts can arrive before automatic turn delivery. See the [ordered versions](progression.md).

**What changes:** retain A03's thread/interactive sessions and add a small local
helper that routes a turn notification to a named participant and alerts the user
when a valid entry requests their action, for example “Next: User”.

**Reuse:** current workflow, thread rules, vendor CLIs and terminal environment.
A clean small helper plus those assets is a plausible fallback; it is not a
rebuild of the full stopped contract.

**Evidence:** Claude's final November 9 review proposes this Tier 1. No delivery
mechanism or safe terminal-targeting protocol has been demonstrated here.

**Decision:** supported vendor delivery and terminal input are different options.
tmux send-keys is a proposed mechanism, not an approved or proven one. Verify
recipient identity, ready/busy state and duplicate/cancel behavior before promising
automatic turns; never interpret a successful send as completed work.

**Tradeoff:** smaller than a managed runner but keeps human involvement and may
depend on terminal/session-specific behavior. It does not create distributed
file locks or enforce reviewer isolation merely by routing a message.

Source: [final reviewer entry](../../LOCAL-AGENT-COORDINATOR/thread.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
