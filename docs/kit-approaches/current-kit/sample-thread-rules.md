# Sample thread rules

These are the rules the user ran on OSMS-18685 in November 2026. The complex
orchestration failed on that ticket, and this simple relay through a shared
`thread.md` worked.

## Roles

Use two agents from different vendors or models. One is the writer and the
other is the reviewer. Using different vendors gives the review a second,
independent read of the work.

On OSMS-18685, Codex was the writer and Claude was the reviewer. The user chose
those roles arbitrarily, and they could have been reversed. Set the roles at the
start of each piece of work.
[thread.md](../../LOCAL-AGENT-COORDINATOR/thread.md) has a version where the
user assigns the roles.

## Who passes the turn

### Option 1: The user relays (what worked on OSMS-18685)

The user tells each agent "your turn" when the other one has finished. This is
the simplest setup and the one that has worked in practice.

### Option 2: An orchestrator agent relays

An orchestrator agent takes over the relay. It sends "your turn" to the writer
or the reviewer after reading each entry's `Next:` line. It stops and hands
control to the user at every point where the user decides: stage approval,
choosing which findings to fix, `Question for user:` and `Ready for user`.

The orchestrator only passes turns. It doesn't do the work or change the rules.
It doesn't rewrite or summarize findings either, because the writer reads them
directly in `thread.md`.

This adds a third agent, and the complex orchestration on OSMS-18685 failed.
Use this option when the relay itself is the slow part, and keep the
orchestrator this narrow.

### Option 3: The orchestrator is also one of the two agents

One agent can relay turns and also act as the writer or the reviewer.

- **Orchestrator and reviewer (recommended).** The reviewer edits only
  `thread.md`, so its own work is light, and it can't change code. Each
  stage still gets a review, because the agent that writes the code is not the
  one that decides when review happens.
- **Orchestrator and writer (avoid).** The writer would decide when its own
  work gets reviewed. It could skip a review, end early or report findings
  as fixed without the reviewer checking. If you use this setup anyway, the
  writer must hand off to the reviewer after every writer entry.

With either combination, the user still makes every decision listed in Option 2.

## Rules

The rules below are adapted from OSMS-18685. They use "writer" and "reviewer"
in place of Codex and Claude so they work with either role assignment. The
orchestrator rule applies only to Options 2 and 3.

```markdown
# Rules

- **Roles.** Writer: <agent>. Reviewer: <agent>. Orchestrator: <user, or an
  agent>. The user sets these at the start of the work.
- **The orchestrator.** It reads each `Next:` line and sends "your turn" to
  that agent. It stops for the user at stage approval, finding selection,
  `Question for user:` and `Ready for user`. It doesn't edit or summarize
  entries.
- **The writer.** It runs the workflow stages and edits workflow files
  and code.
- **The reviewer.** It edits only `thread.md`, never code or other
  files.
- **The user decides.** The user approves each stage and picks which findings
  to fix.
- **"your turn"** means: read every entry since your last one, do your part,
  append one entry, then stop.
- **Append only.** Head each entry `## <Agent name>|User — YYYY-MM-DD HH:MM`,
  using the agent's name, such as Codex or Claude. Don't edit earlier entries.
- **The writer's entry:** what it did, the files changed, the commit SHA if
  any, and what the reviewer should review.
- **The reviewer's entry:** numbered findings labeled BLOCKER, SHOULD FIX or
  NICE TO HAVE, each with `file:line`. Otherwise "No findings." Report only
  real problems against `jira-source.md` and the contract. No style comments
  and no extra features.
- **The writer fixes only findings the user approves.**
- **Tests:** only the focused tests the plan names for each code task. No new
  e2e tests, no extra suites, no long runs.
- **Ask, don't guess.** If a requirement or setup detail is unclear, write
  `Question for user:` and stop.
- **End every entry with `Next: <who> — <what>`.**
- **At most two review rounds per stage.** Then write `Ready for user` and stop.
```
