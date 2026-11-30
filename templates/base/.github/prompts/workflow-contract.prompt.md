---
name: contract
description: Fetch ticket, create a searchable ticket index, and draft a Strategic Contract and Reproduction Guide for a new task.
agent: Architect
model: claude-3-5-sonnet-20241022
tools: [agent, search, read, write, github, atlassian/atlassian-mcp-server/*]
infer: false
target: vscode
auto-read:
  - workflow/${ticket}/pre-context.md
  - .github/lessons-learned.md
---

## Writing Requirements — All Agents

Before drafting, read `docs/writing-style-guide.md` when the workspace provides
it; otherwise read `.github/skills/writing-style-guide/SKILL.md`. Apply the guide
to the first draft, not only after the user requests an edit.

Before saving any major Markdown document for user review:

1. Lead with the problem, intended change, current status and decision needed.
2. State who does what in short, direct sentences. Explain unfamiliar terms
   through their effect; keep exact identifiers where readers need them.
3. Give each paragraph or bullet one job. Split dense task paragraphs into the
   change, reason and verification. Put shared constraints in one place and
   link detailed source/code notes rather than repeating them throughout.
4. Review the actual prose against the guide's editing checklist. Rewrite dense
   sentences and repeated caveats before saving; reading the guide or adding
   headings alone does not satisfy this step.
5. Check the edited draft against its source. Preserve required sections, ACs,
   task IDs, dependencies, paths, commands, expected results, evidence and
   approval boundaries. Separate proposals, completed work and pending checks.

Apply this drafting-and-editing pass to contracts, plans, scans, reproduction
guides, reviews, proposals and other substantial Markdown the user must review.
Plain language applies to technical contracts too; precision does not require
dense prose. Write only this stage's authorized artifacts. This pass adds no
approval gate, mandatory separate agent or checklist artifact.

### Contract readability

Follow the shared writing rules in `AGENTS.md` and the writing guide directly;
these requirements apply to Claude, Codex and Copilot alike. Use parallel
subpoints when scope, risks, decisions or open questions combine several ideas.
For example, keep Recommendation, Reason and Confirmation needed in the same
order across comparable decisions. Preserve EARS ACs and their evidence links;
use a table or labeled subpoints rather than compressing requirements into dense
paragraphs. Keep short context explanations as prose when that is clearer.

# Inputs
- ticket: ${input:ticket}         # short form: PROJECT-123  OR full URL: https://your-domain.atlassian.net/browse/PROJECT-123
- output_dir: ${input:output_dir} # optional — auto-derived from ticket ID if omitted
- context: ${input:context}       # optional — file path(s) to additional context (comma-separated or single path)
- tracker_url: ${input:tracker_url}  # optional — use this URL directly instead of deriving from ticket ID. Supports Linear, GitHub Issues, or any tracker URL.
- --solo                          # optional — single-agent mode: no Reviewer involvement, all Next: lines route to User
- --relay-tmux='writer=<agent>@<target>,reviewer=<agent>@<target>' # optional — automate existing-session handoffs; off by default

`--relay-tmux` requires exact existing tmux pane targets for both roles and
cannot be combined with `--solo`. Example shape:
`run contract ticket=PROJECT-123 --relay-tmux='writer=Codex@session:window.pane,reviewer=Claude@session:window.pane'`.
Use exact targets returned by `tmux list-windows` and `tmux list-panes`; do not
guess a window name or silently rewrite a target. Without this flag, handoffs
remain manual. The durable queue helper must be installed with `--with-relay`
or `--all`; see team-kickoff step 7 for enqueue and receipt commands.

<!--
KIT-UPGRADE NOTE (from OSMS-18682, deferred): Support an explicit local
authoritative source for contract drafting, such as
`workflow/<ticket>/ticket.md`. When the user says the external ticket has
already been fetched and consolidated locally, the contract stage should skip
Atlassian/URL fetching, record `source: local-file`, and treat that file as
the ticket source. Keep `context=` as supplemental context rather than making
users choose between a local source and the standard ticket-shaped workflow.
Reconcile this behavior with the existing `pre-context.md` no-tracker path.
-->

# Active Workflow State
This stage starts or switches the active workflow.

After resolving `ticket` and `output_dir`, update the file below. If it already
points to a different ticket that isn't closed out, keep that ticket's values as
`previous_*` lines (for example `previous_active`, `previous_next_stage`) so the
user can switch back.

```text
workflow/.active-workflow.md
```

Use this format:

```md
# Active Workflow
ticket: <PROJECT-ID>
ticket_url: https://your-domain.atlassian.net/browse/<PROJECT-ID>
output_dir: <resolved output_dir>
last_completed_stage: none
next_stage: contract
solo: <true if --solo was passed, false otherwise>
updated_by: workflow-contract
```

# 0. Normalize Inputs
Before doing anything else, resolve the working values of `ticket` and `output_dir`:

1. **Ticket ID extraction** — If `ticket` is a short ID (matches `[A-Z][A-Z0-9]+-\d+`), expand it:
   - `ticket` → `https://your-domain.atlassian.net/browse/<ID>`
   - If `output_dir` was not provided, set it to `workflow/<ID>`
2. **Local ID (no tracker)** — If `ticket` is neither a short ID nor a URL, such as `HACK-tower`, treat it as local work with no external ticket:
   - Set `output_dir` to `workflow/<ID>` if not provided, and `ticket_url` to `""`.
   - Use `${output_dir}/pre-context.md` as the ticket source and record `source: local-file` in `index.md` and `.active-workflow.md`.
   - Skip §0.5 and §1. If `pre-context.md` is missing, ask the user to describe the work, write it to `pre-context.md`, then continue.
3. **Full URL provided** — If `ticket` is already a full URL, extract the ticket ID from the path segment and set `output_dir` to `workflow/<ID>` if not explicitly provided.
4. **tracker_url override** — If `tracker_url` is provided, use it as the external ticket URL and skip Jira URL derivation. Store it in `.active-workflow.md` as `ticket_url`.
5. **Context files** — If `context` was provided, read each file path listed. Treat their contents as authoritative developer-provided context alongside `pre-context.md`. They override assumptions from the ticket alone.
6. **Inline context** — Treat any additional instructions in the invocation, such as "draft contract but also consider x.md", as authoritative developer context. If a file path is mentioned, read it before drafting.
7. Confirm the resolved values internally before proceeding. Do not ask the user to confirm — just use them.

# 0.5 Resolve Tracker From Prefix Map
Before fetching, check for `workflow/ticket-prefixes.md` at the workspace root. If present, parse it and look up the ticket's prefix (the letters before the `-`, e.g. `HH` in `HH-012`).

- **Row found, tracker=github** — record the source repo (e.g. `meldejesus77/household`) and the numeric portion of the ticket (e.g. `12`). Use fetch **Option A-GitHub** below.
- **Row found, tracker=none** — skip remote fetch entirely. Expect the ticket body in `${output_dir}/pre-context.md`. If pre-context is missing, ask the user to paste the ticket body.
- **Row not found, or map file absent** — fall through to the Jira/URL/manual fetch options below.

# 1. Fetch Ticket Content
Try the following in order — use the first one that succeeds:

**Option A-GitHub — gh CLI (when prefix map resolved to github):**
Run in the terminal:
```
gh issue view <NUMBER> --repo <OWNER/REPO> --json title,body,state,labels,url
```
Parse the JSON. Use `title`, `body`, and `labels` as the ticket content. Record `url` as the ticket URL. If `gh` returns non-zero (auth expired, repo not found, issue missing), do NOT fall through silently — surface the error to the user and stop.

**Option A-Jira — Atlassian MCP (preferred for Jira):**
Use the `atlassian/atlassian-mcp-server/*` tool to fetch the Jira ticket at `${ticket}`. Use this when the prefix map didn't resolve or the ticket format matches a Jira URL.

**Option B — URL fetch fallback:**
If neither GitHub nor MCP applies, attempt `#fetch ${ticket}` to retrieve the ticket page directly.

**Option C — Manual fallback (if all above fail):**
Do NOT stop. Instead:
1. Inform the user: "Ticket fetch unavailable. Please paste the ticket title, description, and acceptance criteria here and I will draft the contract from that."
2. Wait for the user to paste the content, then continue.

---

# 1.5 Initialize Ticket Directory Index
Ensure `${output_dir}` exists. Before writing `prompt.md`, `reproduce.md`, or `handoff.md`, create or update:

**Thread init (non-solo mode only):** If `${output_dir}/thread.md` does not exist, create it from `.github/templates/thread.md.template`, substituting `${ticket}` and today's date. If the user named the Writer and Reviewer agents, fill in the Roles table; otherwise put your own agent name in the Writer row and ask the user to name the Reviewer in the final prompt. If `--relay-tmux` was supplied, record the absolute workspace root, both agent names and exact targets, set `Mode: tmux` and `Review fix policy: auto-fix-in-scope`, and validate that both panes exist and their canonical working directories are the workspace root or a descendant. If validation fails, leave the mode manual and explain the fallback. If `thread.md` already exists, read the Roles section, Relay configuration and last 5 entries before proceeding; do not overwrite existing settings.

```text
${output_dir}/index.md
```

This is the ticket directory's searchable front door. It should make the work findable with repository search, `rg`, or AI context search even before the full contract is read.

Before writing the index, read `${output_dir}/pre-context.md` if it exists and incorporate any developer-provided paths, links, domain terms, or constraints into the metadata.

Use the format in `.github/templates/index-md.template.md` for the index.md file.

Rules:
- **`aliases` is the keyword discoverability field.** Generate 5–10 aliases covering: how a developer would describe the problem in conversation, user-facing terminology, component or service names, related system names, abbreviations, and synonyms for the core concepts. Think: what would someone type in search if they forgot the ticket ID?
- **`description`** must be plain language — no ticket-speak. This is what shows in Obsidian hover previews and full-text search results.
- **`tags`** follow the taxonomy in `workflow/TAGS.md`. Use `area/`, `type/`, and `component/` prefixes. Consult the taxonomy before inventing new tags.
- Do not leave placeholder metadata if the ticket content provides a better value.
- If `index.md` already exists, update its frontmatter and artifact list without deleting human-authored notes.
- For change-request directories, set `type: change-request` and add the parent ticket to `related`.

# 2. Research & Discovery
Before drafting the contract:

0. **Read pre-context** — If `${output_dir}/pre-context.md` was not already read during index initialization, check for it now and read it in full if it exists. It contains developer-provided context (file paths, API routes, third-party integrations, known constraints) that must be incorporated into the contract and should override any assumptions made from the ticket alone.
1. **Fetch external context** — Use `search` or `agent` to review relevant code, docs, `AGENTS.md`, and `.github/lessons-learned.md`. If workspace-specific coding conventions are needed, read `.github/copilot-instructions.md` at that point.
2. **Similar-Issue Search** — Scan `.github/archive/` for past handoff logs relating to this feature or domain.
3. **Investigate prior work** — If a GitHub diff or Jira link is provided, summarize relevant findings.
4. **Identify gaps, ambiguities, or missing ACs** — Produce an Open Questions list.

STOP after discovery. Do not create plan.md yet.

---

# 3. Draft the Strategic Contract

Your goal is to distill all ambiguous requirements into a complete, immutable **Strategic Contract** before any plan or code is produced. Wait for **Human Approval (Gate A)** before any Plan-Agent work begins.

## 3.1 Summary (Context + Problem)
- **Context:** Why this work matters.
- **Problem Statement:** What is being solved.
- **In-Scope**
- **Out-of-Scope**

## 3.2 Acceptance Criteria (AC)
Create a list of **observable, testable outcomes.**
Each AC must map to later evidence in `test.md`.

### EARS Notation for Acceptance Criteria

See `.github/references/EARS-notation.md` for EARS notation patterns.

Each AC must use exactly one EARS pattern and map to at least one evidence entry in `test.md`.

## 3.3 Non-Functional Requirements (NFRs)
Include:
- Performance
- Reliability
- Observability
- Security & Privacy
- Compatibility constraints

## 3.4 Architectural Constraints & Guardrails
Document:
- Boundaries
- Interfaces
- Allowed patterns
- Forbidden patterns
- Design tradeoffs
- Tech debt considerations

## 3.5 Risks & Mitigations
List at least 3 major risks and their mitigations.

## 3.6 Evidence Strategy (for test.md)
For each AC define:
- How it will be validated
- Evidence type (CLI, screenshot, logs, metrics, traces)

## 3.7 Failure & Recovery Protocol
Include pivot logic:
- Task fails ≥3 attempts triggers Backtrack & Pivot
- Human approval required for pivot path

## 3.8 Promotion Targets
List any rules or lessons that should likely be considered during Closeout for `.github/lessons-learned.md` or `.github/copilot-instructions.md`.

## 3.9 Open Questions
List all unresolved ambiguities requiring human clarification.

## 3.10 Reproduction Document (reproduce.md)
Create a detailed, step-by-step guide for reproducing the issue.

`reproduce.md` is a human-facing QA artifact. Write it in plain, scan-friendly language that any teammate can follow without knowing the ticket history.

**Contents:**
- **Prerequisites:** Environment, setup, tools needed
- **Route/URL:** Exact path to navigate to (e.g., `/schedule`, `/dashboard`)
- **Step-by-step instructions:** What to do, what you see, what should happen
- **Summary table:** Current behavior vs. expected behavior
- **Debugging tips:** Browser console, DevTools, accessibility tools
- **Expected outcome after fix:** How to verify the fix works
- **Accessibility verification:** Screen reader + keyboard navigation steps

**Purpose:** This becomes the acceptance test reference for QA and validation — reproducible by any team member without domain knowledge.

Style and precision:
- Apply the writing guide to both `prompt.md` and `reproduce.md` on their first
  draft. The contract must be as readable as the QA guide.
- Preserve the contract's AC traceability, NFRs, risks, constraints and evidence
  strategy. Explain them directly; do not substitute a summary for required detail.

---

# 4. Context Engine Initialization
After drafting the contract, initialize **handoff.md** with:
- Strategic Intent (Why)
- Relevant references (ticket links, diffs, docs)
- Identified risks and ambiguities

Set compaction rule: at each stage boundary, if handoff.md exceeds 150 lines, trigger Compactor. Don't compact partway through a stage.

---

# 5. Constraints
- **Altitude:** Stay strategic; do NOT produce code, file diffs, or low-level implementation details.
- **Immutable Contract:** Once approved, Contract cannot change; a new contract must be drafted for scope changes.
- **No Plan Creation:** Only Plan-Agent may generate `plan.md`. You only **approve**, revise, or reject plans.
- **Checkpoint Gate A:** STOP after initializing `index.md` and drafting `prompt.md` and `reproduce.md`. Wait for human approval before any planning.

---

# 6. Output
Write **three files**:

1. **`${output_dir}/index.md`** — The searchable ticket directory index
2. **`${output_dir}/prompt.md`** — The Strategic Contract (sections 3.1–3.10)
3. **`${output_dir}/reproduce.md`** — The Reproduction Guide (section 3.10)

`prompt.md` and `reproduce.md` are part of **Gate A** and must be reviewed by the human before proceeding to planning. `index.md` is a search/navigation aid and should be kept current if the title, summary, key terms, paths, or links become clearer during Contract.

Also update `workflow/.active-workflow.md`:

```md
# Active Workflow
ticket: <PROJECT-ID>
ticket_url: https://your-domain.atlassian.net/browse/<PROJECT-ID>
output_dir: ${output_dir}
last_completed_stage: contract
next_stage: plan
available_next_commands: "run plan"
updated_by: workflow-contract
```

---

# 7. Final Prompt to Human
If `Next:` is the Reviewer (§8), end with the Reviewer hand-off block from
`.github/skills/team-kickoff/SKILL.md` instead of this question. Otherwise,
after writing the index and both Gate A files, ask:

> "I have initialized the ticket index and drafted the Strategic Contract and Reproduction Guide.
>
> Review these files:
> - `${output_dir}/index.md` — Searchable ticket index (title, metadata, terms, artifact map)
> - `${output_dir}/prompt.md` — Strategic Contract (ACs, NFRs, risks, etc.)
> - `${output_dir}/reproduce.md` — Reproduction Guide (step-by-step to reproduce the issue)
>
> Shall I proceed to Gate B (Plan-Agent), or do you want revisions?"

---

# 8. Stage Completion
After writing the index and both Gate A files:
- Announce: "Stage Complete: Contract (Gate A)."
- **Thread entry (if `${output_dir}/thread.md` exists):** Append one entry before handing off:
  ```
  ## <Agent> (Writer) — YYYY-MM-DD HH:MM
  Stage: Contract (Gate A) complete.
  Contract drafted: [one sentence on scope].
  Key constraints: [one sentence].
  Next: [see Reviewer assessment below]
  ```
- **Reviewer assessment (non-solo mode only):** Briefly assess whether independent review is warranted — ambiguous ACs, conflicting constraints, high delivery risk, or broad scope. If yes, say so in one sentence, set `Next:` to `Reviewer — run independent-review on prompt.md` and output the Terminal B kickoff. If no, set `Next:` to `User — approve Gate A` and skip the kickoff. In solo mode, always set `Next:` to `User — approve Gate A` with no Reviewer suggestion.
- **Terminal B kickoff (non-solo, Reviewer warranted only):** In manual mode, end the final message with the Reviewer hand-off block in `.github/skills/team-kickoff/SKILL.md` ("Writer: handing off to the Reviewer"), naming the Reviewer from the Roles table. In tmux mode, validate and send the handoff after appending the thread entry. In either mode, pause at Gate A and any `Question for User:`.
- **Grilling check:** Briefly assess whether the spec has ambiguous requirements, conflicting constraints, unclear scope, or high delivery risk. If any of those are present, say so in one sentence and suggest: `grill-me on the contract`. If the spec is clear and low-risk, skip the suggestion entirely.
- **If the invocation included `--review`** (e.g. `run contract --review`), immediately chain into contract-review:
  ```
  @Reviewer
  #read .github/prompts/workflow-contract-review.prompt.md

  run contract-review
  ```
  Then STOP after the review completes. Do not proceed to plan.
- **Otherwise**, provide the exact next command:
  ```
  @Plan-Agent
  #read .github/prompts/workflow-plan.prompt.md

  run plan
  ```

STOP. Wait for human approval.
