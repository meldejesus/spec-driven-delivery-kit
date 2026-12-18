---
title: Adopt or extend an existing coordinator
approach: A09
job: current-kit-fallback
status: candidate
created: 2026-11-10
---

# Adopt or extend an existing coordinator

**What changes:** evaluate existing coordination primitives instead of building
all state, mail and ownership mechanisms. This is a build-versus-reuse choice,
not another local kit already implemented.

**Reuse:** whatever candidate actually proves useful, plus current kit stages,
roles and selected safeguards. Candidate names in the historical research
include Agent Loom, MCP Agent Mail, Command Center and Beads.

**Evidence:** the dated comparison used documentation/selected source. It did
not establish any installed candidate as a drop-in match. No tool trial should
be inferred, and this inventory is not a current feature/support audit.

**Tradeoff:** less custom code only if setup, permissions, recovery and integration
effort really fall. Different ownership/review semantics must be explicit;
existing features do not waive the selected requirements.

**Constraint:** standalone third-party apps/services require company approval.
Scripts/libraries/skills/plugins are acceptable categories, not unconditional
approval of a specific package or new data/model provider.

Source: [historical alternatives](../../LOCAL-AGENT-COORDINATOR/alternatives-comparison.md).
This option remains parked during sorting; no mandatory Agent Loom trial.

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
