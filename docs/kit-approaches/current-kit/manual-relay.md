---
title: Integrate a shared thread into the current kit
approach: A03
job: current-kit-fallback
status: working-baseline
created: 2026-11-10
---

# Integrate a shared thread into the current kit

**User clarification, 2026-11-10:** baking thread.md into the current process is
level 1, not the whole scope of every future revision. The user wants the more
sophisticated approaches preserved in an [ordered progression](progression.md).
A new runtime is unnecessary for level 1. This records direction, not Gate A
approval or permission to implement the stopped coordinator contract.

**What changes:** provide a thread template with user-assigned Writer/Reviewer
roles, create/link the thread when work starts, and make existing stage/handoff
instructions read new entries and append one concise result and next action.
The user relays “your turn” and selects accepted review findings.

Keep the approved contract/plan and verification evidence authoritative. Thread
entries reference task IDs, versions and evidence rather than copying full
documents. The thread records discussion and handoffs; it does not become a
second plan or a replacement for the state journal.

**Reuse:** the entire current kit workflow and existing terminal sessions.
No model runner, broker or new application is required.

**Evidence:** the reviewer/user report says this worked on OSMS-18685 after a
more complex setup failed. That is reported experience, not a newly repeated
test or proof that automated terminal delivery works.

**Tradeoff:** smallest setup/maintenance scope, but manual turn delivery remains.
Prompt rules provide cooperative role behavior, not enforced write prevention.

**Relation:** this is level 1 of Job B. Levels 2–4 can add structured handoffs,
alerts and verified delivery; later branches retain managed runners and broader
coordination. A02 simplification can apply throughout. No helper script, Redis,
plugin or automated terminal input is needed for level 1.

Sources: [latest thread](../../LOCAL-AGENT-COORDINATOR/thread.md),
[sample rules](sample-thread-rules.md).

Use the [comparison register](../index.md#decisions-for-this-comparison) for
selection. This brief is not an approved contract, implementation task or trial.
