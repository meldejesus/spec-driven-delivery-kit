---
name: contract
description: Fetch ticket, create a searchable ticket index, and draft a Strategic Contract and Reproduction Guide for a new task.
agent: Architect
model: claude-sonnet-4-6
tools: [agent, search, read, write, github, atlassian/atlassian-mcp-server/*]
infer: false
target: vscode
auto-read:
  - workflow/BACKLOG.md
  - workflow/${ticket}/pre-context.md
  - .github/lessons-learned.md
  - .github/policies/relay.md
  - .github/policies/artifacts.md
---

# Stage Entry Check

If `ticket` input is provided and `workflow/<ticket>/.state.md` exists: read it
and check `next_stage`. If `next_stage` does not equal `contract`, stop and
report: "workflow/<ticket>/.state.md shows next_stage: <value>. Run `run <value>
ticket=<ticket>` instead."

Otherwise (no ticket yet or no .state.md): read `workflow/.active-workflow.md`.
If `active_ticket` is set, derive ticket from it. If `next_stage` does not equal
`contract`, stop and report: "Active workflow shows next_stage: <value>. Run
`run <value>` instead."

# Inputs

- ticket: ${input:ticket}
- output_dir: ${input:output_dir}   # optional — auto-derived from ticket ID if omitted
- context: ${input:context}         # optional — file path(s) to additional context
- tracker_url: ${input:tracker_url} # optional — override ticket URL
- --solo                            # optional — no Reviewer; all Next: lines route to User
- --relay-tmux <writer>/<reviewer>  # optional — enable tmux relay; set pane IDs in thread.md

# 0. Normalize Inputs

1. **Short ID** (`[A-Z][A-Z0-9]+-\d+`): expand to Jira URL; set `output_dir` to `workflow/<ID>` if not provided.
2. **Local ID (no tracker)**: set `ticket_url: ""`, `output_dir: workflow/<ID>`, `source: local-file`. Use `${output_dir}/pre-context.md` as source; skip §0.5 and §1. If pre-context.md missing, ask the user to describe the work, write it to pre-context.md, then continue.
3. **Full URL**: extract ticket ID; set `output_dir` if not provided.
4. **tracker_url override**: use as ticket URL; skip Jira derivation.
5. **context files**: read each. Treat as authoritative alongside pre-context.md.
6. **Inline context**: read any file paths mentioned in the invocation.

# 0.5 Resolve Tracker From Prefix Map

Check `workflow/ticket-prefixes.md`. If present, look up the ticket prefix:
- **tracker=github**: use `gh issue view <NUMBER> --repo <OWNER/REPO> --json title,body,state,labels,url`. Surface errors; do not fall through silently.
- **tracker=none**: expect body in `${output_dir}/pre-context.md`; ask user to paste if missing.
- **Not found**: fall through to §1.

# 1. Fetch Ticket Content

Try in order — use the first that succeeds:
- **GitHub (gh CLI)**: `gh issue view <NUMBER> --repo <OWNER/REPO> --json title,body,state,labels,url`
- **Jira MCP**: `atlassian/atlassian-mcp-server/*` tool
- **URL fetch fallback**: `#fetch ${ticket}`
- **Manual fallback**: ask the user to paste title, description, and ACs; continue from that input

# 1.5 Initialize Ticket Directory

Ensure `${output_dir}` exists. Create or update `${output_dir}/index.md` using `.github/templates/index-md.template.md`.

Rules:
- `aliases`: 5–10 terms covering how developers would search for this work.
- `description`: plain language; no ticket-speak.
- `tags`: use `workflow/TAGS.md` taxonomy (`area/`, `type/`, `component/`).
- If index.md exists, update frontmatter and artifact list; don't delete human notes.

**Thread init (non-solo only):** If `${output_dir}/thread.md` does not exist, create it from `.github/templates/thread.md.template`, substituting `${ticket}` and today's date. If it already exists, read the last 5 entries before proceeding.

**Relay setup:** If `--relay-tmux <writer>/<reviewer>` was passed, write to the relay configuration block in thread.md:
```
- Mode: tmux
- Workspace root: <absolute path to workspace root>
- Writer tmux target: <writer>
- Reviewer tmux target: <reviewer>
```

# 1.6 Session Registration

After `${output_dir}` and `${ticket}` are resolved, before any research:

1. Read `workflow/.sessions.md` if it exists. For each entry matching `${ticket}`:
   - **Different path, entry < 24h old, path exists:** warn user and require `y` to continue.
   - **Same or different path, entry > 24h old, OR path no longer exists:** remove stale
     entry silently, log: `[Sessions] Removed stale entry for <ticket> (started <timestamp>).`
2. Append to `workflow/.sessions.md`: `<ticket>  <cwd>  <ISO8601>`
3. Write `workflow/<ticket>/.state.md`:
   ```
   ticket: <ticket>
   ticket_url: <ticket_url>
   output_dir: <output_dir>
   last_completed_stage: ""
   next_stage: contract
   source: <source>
   updated_by: workflow-contract
   ```

# 2. Research & Discovery

1. Read `${output_dir}/pre-context.md` if not yet read.
2. Search relevant code, docs, `AGENTS.md`, `.github/lessons-learned.md`.
3. Scan `.github/archive/` for related past handoff logs.
4. Identify gaps, ambiguities, or missing ACs → Open Questions list.

STOP after discovery. Do not create plan.md.

# 3. Draft the Strategic Contract

Distill all requirements into a complete Strategic Contract. Apply the writing
guide from `.github/skills/writing-style-guide/SKILL.md` on the first draft.

## 3.1 Summary
- **Context:** Why this work matters.
- **Problem Statement:** What is being solved.
- **In-Scope** / **Out-of-Scope**

## 3.2 Acceptance Criteria
Observable, testable outcomes using EARS notation. See `.github/references/EARS-notation.md`.
Each AC maps to at least one evidence entry in `test.md`.

## 3.3 Non-Functional Requirements
Performance, reliability, observability, security, compatibility.

## 3.4 Architectural Constraints & Guardrails
Boundaries, interfaces, allowed and forbidden patterns, design tradeoffs.

## 3.5 Risks & Mitigations
At least 3 major risks with mitigations.

## 3.6 Evidence Strategy
For each AC: validation method, evidence type (CLI output, logs, screenshots).

## 3.7 Failure & Recovery Protocol
Task fails ≥3 attempts → Backtrack & Pivot; human approval required.

## 3.8 Promotion Targets
Rules or lessons to surface during Closeout for `lessons-learned.md`.

## 3.9 Open Questions
All unresolved ambiguities requiring human clarification. Resolve what you can from context; flag what you cannot.

## 3.10 Reproduction Guide (reproduce.md)
Step-by-step QA artifact any teammate can follow:
- Prerequisites, route/URL, step-by-step instructions, current vs. expected behavior table, debugging tips, expected outcome after fix, accessibility verification.

# 4. Initialize handoff.md
Write to `${output_dir}/handoff.md`: strategic intent (Why), relevant references, identified risks and ambiguities. Set compaction rule: compact at each stage boundary if handoff.md exceeds 150 lines; never mid-stage.

# 5. Constraints
- Stay strategic. No code, file diffs, or implementation details.
- Once approved, the contract is immutable. Scope changes require a new contract.
- Only Plan-Agent may generate plan.md.
- **Gate A:** STOP after writing index.md, prompt.md, reproduce.md. Wait for human approval.

# 6. Stage Completion

**Write guard:** Read `workflow/<ticket>/.state.md`. If `last_completed_stage`
already equals `contract`, skip the write. Otherwise write to
`workflow/<ticket>/.state.md`:

```
ticket: <ticket>
ticket_url: <ticket_url>
output_dir: <output_dir>
last_completed_stage: contract
next_stage: plan
available_next_commands: "run plan"
source: <source>
updated_by: workflow-contract
```

Update `workflow/.active-workflow.md` as pointer only:

```
active_ticket: <ticket>
state_file: workflow/<ticket>/.state.md
updated_at: <ISO8601>
```

**Thread append (non-solo only):** Append to `workflow/<ticket>/thread.md` using `echo`:
```
## <Agent> (Writer) — YYYY-MM-DD HH:MM
Stage: Contract (Gate A) complete.
[One sentence on scope; one sentence on key constraints.]
Next: Reviewer — run independent-review on prompt.md
```
In solo mode, set `Next: User — approve Gate A`.

**Relay handoff (tmux mode only):** Read the `Mode` line from the relay
configuration block in `workflow/<ticket>/thread.md`. If `Mode: tmux`, follow
the relay handoff steps in `.github/policies/relay.md`. If `Mode: manual`, skip.

**Final message to user:**
> "Contract and Reproduction Guide written. Review:
> - `${output_dir}/index.md`
> - `${output_dir}/prompt.md`
> - `${output_dir}/reproduce.md`
>
> Approve Gate A to proceed to plan, or request revisions."

STOP. Wait for human approval.
