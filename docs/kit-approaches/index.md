---
title: Compare delivery-kit approaches
type: approach-comparison
status: sorting
created: 2026-11-10
source: local-conversation-and-workspace-files
tags:
  - area/admin
  - type/spike
  - component/delivery-kit
description: Sort a new kit design from fallback updates to the current kit. The old coordinator workflow is stopped; no build approach is approved.
aliases:
  - new kit versus current kit
  - token efficient delivery kit
  - coordinator approaches
  - agent orchestration alternatives
  - fallback workflow kit
  - tmux ticket navigation
---

# Compare delivery-kit approaches

The user stopped the current LOCAL-AGENT-COORDINATOR contract workflow on
2026-11-10 to sort the accumulated approaches. Its Gate A was never approved.
Existing files remain in place as sources; their former “next” instructions
do not authorize continuation. This directory is the active comparison workspace.

## Two intended jobs

| Job | Intended outcome | Current direction |
|---|---|---|
| New kit | A new runtime preserving the present workflow and selectively reusing good prompts, skills and agents | [A01 context](new-kit/context.md); likely primary kit, still a concept rather than an approved build |
| Current-kit fallback | Improve the current kit in selectable coordination levels | [Progression levels 1–7](current-kit/progression.md): begin with A03 thread integration and preserve the more advanced options. |

The intended destination is two kits, not one kit per approach. A03–A09 are
coordination choices for the fallback or reusable components for the new kit.
They need not all be built. No new contract, task plan, installation, model trial
or code implementation is authorized by this sorting step.

## Current-kit revision levels

See the [ordered progression](current-kit/progression.md). The proposed sequence
is: **1 thread integration → 2 structured handoffs → 3 alerts/status →
4 automatic session handoff → 5 managed turns → 6 broader coordination →
7 independent workers**. Later levels are options, not approved requirements.

Levels 4 and 5 offer different session models; the progression explains the
branches. A02 simplification and optional tmux views can apply across levels.
The new kit remains a separate job, not the final compulsory step of this ladder.

## Approach inventory

Setup/maintenance assessments below are design judgments, not measured estimates.
Open one brief when discussing it; do not load the whole directory every turn.

| ID | Approach | Kind / job fit | Evidence and current assessment |
|---|---|---|---|
| [A01](new-kit/context.md) | New kit with workflow engine, selective context and multi-agent adapters | New kit / Job A | New November 10 idea. Highest redesign scope; token reduction must be measured. |
| [A02](current-kit/leaner-kit.md) | Reduce document/prompt overhead in the existing kit | Kit revision / Job B | Recent token-efficiency discussion; can accompany a small relay. No savings benchmark. |
| [A03](current-kit/manual-relay.md) | Integrate shared thread and manual “your turn” into the kit | Small workflow revision / Job B baseline | User clarified that maintaining the thread should be baked into the existing process. No new runner/helper is required for this baseline. |
| [A04](current-kit/relay-helper.md) | Small handoff/notification helper around the thread | Small helper / Job B candidate | Latest reviewer proposal. Potential small build; terminal delivery and safe targeting untested. |
| [A05](current-kit/sequential-runner.md) | Managed sequential headless turns | New helper / Job B alternative or Job A component | Main stopped contract lineage. More control and recovery work than a manual relay; no runtime proof. |
| [A06](current-kit/shared-state-coordinator.md) | Shared progress, cooperative file claims and versioned review records | Coordinator / Job B broader alternative | Original local ticket direction. Does not itself launch idle agents. |
| [A07](current-kit/independent-workers.md) | Independent workers with a durable message broker | Distributed execution variant / optional later component | Redis/adapter notes and pasted idea. More lifecycle, delivery and recovery work; no trial. |
| [A08](current-kit/plugin-integration.md) | Codex plugin/hooks history | Parked historical integration | Retained for traceability, outside the active shortlist. No trial or installation should follow from the old proposal. |
| [A09](current-kit/existing-coordinator-reuse.md) | Adopt or extend an existing coordinator | Reuse alternative / either job | Historical comparison only; no installed-tool acceptance. Company approval can exclude standalone applications. |

Redis, vectors, schemas, caching and model routing are mechanisms, not additional
kit approaches.

## tmux and terminal organization

[tmux ticket/participant views](components/ticket-terminal-views.md) are an
optional component for either kit. They organize ticket sessions, participant
windows and live/retained output in the existing terminal environment. This is
separate from scheduling, safe message delivery and token reduction.

A04 also records proposed tmux-based turn delivery. That mechanism remains
untested and unselected; navigation support alone does not prove safe automatic
handoffs. No new terminal dependency or configuration change is authorized here.

The Codex plugin is parked historical material, not part of the active
recommendation. Its source references remain so the earlier decision path is
understandable; this does not authorize reopening its trial.

## What the old files represent

All links below refer to the stopped source folder:
[LOCAL-AGENT-COORDINATOR](../LOCAL-AGENT-COORDINATOR/index.md).

| Source family | Meaning |
|---|---|
| ticket.md, prompt.md, reproduce.md, reconciliation.md | Requirements, contract, verification and synthesis for the evolving coordinator/managed-runner design; not four separate kits |
| thread.md and the relocated [sample-thread-rules.md](current-kit/sample-thread-rules.md) | Latest relay proposal, reported experience and unaccepted review findings; sample rules now live beside the fallback brief |
| existing-tools-and-tier-0.md | Plugin-first tiers and later user preferences; not a verified adoption result |
| alternatives-comparison.md | Dated reuse research and historical custom-runner recommendation |
| design-recommendation.md and gate-a-review-followup.md | Review/design feedback across revisions, not separate implementations |
| handoff.md and dated handoff-history files | State and audit history; the latest handoff records the stop |
| z-orchestrator-notes/ | Source sketches for sequential loops, Redis, context ideas and terminal hierarchy |

## Initial recommendation

For Job A, a new small core with selected asset migration is a reasonable clean
start. Keep familiar workflow stages and human gates; replace repeated model
bookkeeping with validated records and generated views.

For Job B, start with A03 as level 1, not as the limit of the revision:
create the shared thread, assign roles, read new entries at handoffs, and append
short results with a next action. Keep manual “your turn” and user selection of
accepted findings. This is a small prompt/template workflow revision, not a new
orchestration runtime. Thread entries link to authoritative plans and evidence
rather than duplicating them.

The user's latest clarification asks to preserve progressively more capable
versions. Levels 2–4 describe that evolution; A05/A06/A07 remain available as
larger execution/coordination choices. A02 can simplify overhead throughout.
The exact kit edits have not been made or approved as an implementation plan;
the stopped coordinator contract remains stopped.

## Decisions for this comparison

This is the single decision register for the sorting work; the stopped ticket's
A1–A7 remain historical and must not drive automatic continuation.

| ID | Decision still to make |
|---|---|
| D1 | Set the boundary of Job A: new kit runtime and asset migration; which current workflow behaviors must remain identical? |
| D2 | Choose the next current-kit level from the progression. Level 1 is thread integration; levels 2–7 preserve richer handoff, alert, delivery and coordination options. Set a first useful stopping point without approving the whole ladder. A08 stays parked. |
| D3 | Define the session mode for each selected scope. Current-kit levels 1–4 retain existing sessions; level 5 offers managed headless turns. Job A chooses its own mode. Role choice remains independent of vendor. |
| D4 | Choose separate source/install boundaries for two kits and identify shared reusable assets without loading conflicting instruction sets together. No source repository is selected yet. |
| D5 | Define token/cost/quality measurements and authorized later validation. Fifty–sixty percent fewer tokens is a target hypothesis, not a promised acceptance result. |

Next: sort these briefs with the user and select one scope for each job. Then
start two separately approved contracts if requested. No new Gate A is approved.
The unrelated workspace active-workflow pointer remains untouched.
