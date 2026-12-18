# Research: Multi-Agent Relay Protocol

A lightweight coordination layer for running multiple AI agents across separate
terminals on a shared ticket. Formalizes the ad-hoc relay approach already in
use: agents communicate through a shared thread file; the user routes by
switching terminals and saying "your turn."

Captured: 2026-11-10

---

## Problem

When working with 2-3 agents in separate terminals (different models or CLIs),
the coordination overhead is manual:
- Each agent needs to be briefed on the team composition at kickoff
- After each agent finishes, the user has to identify who acts next
- Switching terminals and re-establishing context is friction-heavy
- No record of who did what or in what order

The user has been doing this organically for contract, plan, and implement stages.
This doc formalizes that pattern so it can be installed and reused.

---

## Three Files

### `workflow/${ticket}/team.md`

Defined once at kickoff. Every agent reads this first.

```markdown
# Team — PROJECT-123

| Role | Model / CLI | Terminal | Notes |
|---|---|---|---|
| Implementer | Claude Opus (claude-opus-4-7) | Terminal 1 | Codes only — no review |
| Reviewer | Codex CLI | Terminal 2 | Reviews only — no code edits |
| Orchestrator | User | — | Routes between agents, approves gates |

**Session started:** 2026-11-10
**Ticket:** PROJECT-123

## Role rules
- Implementer does not review own work
- Reviewer does not modify code
- After posting to thread.md, the sender states who acts next
- Role changes: update this table and announce in thread.md

## Flexibility
- Orchestrator can also act as Reviewer (same agent, both roles listed)
- Two reviewers: list both as Reviewer-A and Reviewer-B; address thread entries explicitly
- Roles can change mid-ticket: update this file, post one announcement entry
```

---

### `workflow/${ticket}/thread.md`

Append-only communication bus. Every agent reads the tail before acting;
every agent appends one entry when done.

```markdown
# Thread — PROJECT-123

---

## Entry 1 — 2026-11-10 09:15
**From:** @Orchestrator
**To:** @Implementer
**Re:** Kickoff — start with Task 1

Contract approved. Plan ready at workflow/PROJECT-123/plan.md.
Begin Task 1: add validateToken() middleware.
Next: @Implementer

---

## Entry 2 — 2026-11-10 10:30
**From:** @Implementer (Claude Opus)
**To:** @Reviewer
**Re:** Task 3 complete — auth refactor ready

Changed: api/auth.ts:45–67. New validateToken() middleware replaces inline checks.
Diff is clean. No new deps.
Next: @Reviewer

---

## Entry 3 — 2026-11-10 10:52
**From:** @Reviewer (Codex)
**To:** @Implementer
**Re:** Task 3 — one SHOULD FIX

LGTM. One issue: missing token expiry check at auth.ts:52.
Add before proceeding to Task 4.
Next: @Implementer
```

**Entry format:**
```markdown
## Entry N — YYYY-MM-DD HH:MM
**From:** @Role (Model/CLI)
**To:** @Role
**Re:** Subject

Body — what was done, what was found, what is needed.
Next: @Role
```

The `Next:` line is mandatory. It tells the user which terminal to switch to.

---

### `workflow/${ticket}/.active-agent.md`

Single line. Updated by each agent when they post to thread.md.

```
Active: @Reviewer
```

The user glances at this file — no need to scan the thread — to know
which terminal to switch to.

---

## Kickoff Skill

When an agent starts fresh in a terminal, they run:
`use the team-kickoff skill`

The skill instructs the agent to:
1. Read `workflow/${ticket}/team.md` — learn their role and who the other players are
2. Read `workflow/${ticket}/.active-agent.md` — confirm they are the active agent
3. Read the last 10 entries of `workflow/${ticket}/thread.md` — get current state
4. Acknowledge in one line: "I'm @Reviewer (Codex). Task 3 is waiting for review. Reading diff now."

No copy-paste briefing. No re-establishing context manually.

---

## Workflow Example (3-terminal setup)

```
Terminal 1: Claude Opus — @Implementer
Terminal 2: Codex CLI  — @Reviewer
Terminal 3: (optional) Claude Sonnet — @Orchestrator
```

**Kickoff:**
1. User creates `team.md` with the team-setup skill or manually
2. User posts Entry 1 to `thread.md` addressed to @Implementer
3. User tells Terminal 1: "use the team-kickoff skill"
4. @Implementer reads team.md + thread.md, begins Task 1

**Mid-ticket handoff:**
1. @Implementer completes a task, posts Entry N to thread.md addressed to @Reviewer
2. @Implementer updates `.active-agent.md` → `Active: @Reviewer`
3. User sees `.active-agent.md`, switches to Terminal 2
4. User tells Terminal 2: "your turn" (or "use the team-kickoff skill" if fresh)
5. @Reviewer reads thread.md tail, sees the entry addressed to them, begins review

**Role change mid-ticket:**
1. User updates `team.md` — changes Reviewer from Codex to Claude Sonnet
2. User posts one thread entry: "Role change: @Reviewer is now Claude Sonnet (Terminal 3)"
3. All agents reading thread.md will see this

---

## What to Build

| Artifact | Location | Status |
|---|---|---|
| `team.md` template | `templates/base/workflow/team.md.template` | Not built |
| `thread.md` template | `templates/base/workflow/thread.md.template` | Not built |
| `.active-agent.md` | Created at kickoff | Not built |
| `team-kickoff` skill | `.github/skills/team-kickoff/SKILL.md` | Not built |
| `team-setup` skill | `.github/skills/team-setup/SKILL.md` | Not built |

---

## Relationship to Specialist Panel Architecture

See `docs/research-specialist-panel-architecture.md` for the full panel model.

The relay protocol described here is the **lightweight version** — file-based,
no orchestrator agent, human does the routing. It is what you can use today
without building new infrastructure.

The specialist panel architecture is the **evolved version** — an orchestrator
agent reads outboxes, synthesizes briefings, and routes automatically. The relay
protocol is the foundation that panel architecture would be built on top of.

