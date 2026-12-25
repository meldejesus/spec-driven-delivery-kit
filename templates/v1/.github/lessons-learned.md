# Lessons Learned

Project-wide lessons promoted from completed workflow tickets.

Keep this file small and durable:

- Add only lessons that apply beyond one ticket.
- Prefer rules that change future implementation or review behavior.
- Include a short source note, such as the originating ticket or PR.

## Template

```md
## Short Lesson Title (PROJECT-123)

What was learned and why it matters.

Rule: The concrete behavior future agents/developers should follow.
```

## Artifact Poll Over Send-Keys for Stage Transitions (KIT2-001)

v1 relay used tmux send-keys to push stage hand-offs. This caused race conditions
and required knowing exact tmux targets at workflow start.

Rule: Stage transitions should use a pull model — each stage reads
`.active-workflow.md` at startup and stops if `next_stage` doesn't match.
Never push stage transitions via send-keys or agent-to-agent messages.

## Write Guard on Stage Completion Files (KIT2-001)

Agents that write stage completion to .active-workflow.md must first read
`last_completed_stage`. If it already equals the current stage, skip the write.
This prevents silent overwrites on agent retry.

Rule: Read before write on any shared state file. Skip the write if the value
is already correct. Document this guard in the stage prompt as required behavior.

## Shared Agent Rules Belong in One File, Not Every Prompt (KIT2-001)

Repeating shared instructions (writing style, relay rules, format guides) in every
stage prompt inflates token cost and creates drift when rules change.

Rule: Instructions that apply to all agents belong in a workspace-level file
loaded once at session start (CLAUDE.md, AGENTS.md, PROTOCOL.md). Reference
that file from individual prompts rather than duplicating the content.

## Separate Policy Files from Stage Prompts (KIT2-001)

Mixing gate definitions, field specs, and relay rules into stage prompts makes
them long and hard to audit. When a rule changes, every prompt needs updating.

Rule: Put policy (gate conditions, artifact definitions, relay rules) in
dedicated policy files (≤150 lines each). Stage prompts reference policy files
rather than repeating their contents.

## Distinguish Guarded Relay from Raw Send-Keys (KIT2-003)

KIT2-001's no-send-keys policy banned relay.py along with raw send-keys.
relay.py guards against race conditions via composer detection, receipt
tracking, and retry — the original problems don't apply to it.

Rule: Raw tmux send-keys from stage prompts is forbidden. A guarded relay
(composer check before inject, receipt acknowledgment after) is permitted.
Never conflate the two in policy documents.

## Session-Scoped Features Belong in thread.md Config Block (KIT2-003)

relay.py activation uses Mode: tmux in thread.md rather than a flag on
every run command. Set once at contract time; all stages read it.

Rule: Opt-in session features go in the thread.md relay configuration block.
Stage prompts read the block; users set it once via --relay-tmux at contract.

## Record Completion Before Archiving in Auto-Advance Flows (KIT2-002)

An auto-advance step that runs after archiving can no longer write to the
ticket's thread.md or read state fields that point at the current ticket.

Rule: In any auto-advance flow, record completion (thread append, state file
closeout fields) before moving or archiving the ticket folder. Order: record →
archive → advance state. Never interleave.

## Enforcement Guards Must Check the Field Live at Execution Time (KIT2-002)

An enforcement guard that checks last_completed_stage == closeout inside
the closeout prompt will always fire: last_completed_stage equals `review`
when closeout runs (the review stage writes its own name). The correct field
is next_stage, written by review as `closeout` to point forward.

Rule: Before writing a guard, trace which stage writes each field and what
value it holds at the guard's execution point. Check the field that is in
the correct state at that moment, not the one with the most intuitive name.
