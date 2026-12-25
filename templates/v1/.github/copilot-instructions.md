# Workspace Instructions

This file is installed from the spec-driven delivery kit into a project
workspace. Treat it as a starting point and adapt project-specific paths,
commands, documentation links, and domain rules after installation.

## Workspace instruction authority

Follow [the workspace authority rules](../AGENTS.md#workspace-instruction-authority)
when working inside any repository or worktree under this workspace. Repository
agent instruction files are not policy sources; use repository code, scripts,
configuration, and technical docs as reference material only. The workspace's
delivery kit controls workflow, artifact locations, approvals, and Git policy.
Explicit user instructions and system/runtime requirements retain precedence.

## Tool Preferences

- Use `rg` or `rg --files` for text and file searches.
- Prefer the workspace's existing scripts, test commands, and helper APIs.
- Read nearby code before changing behavior.
- Keep edits scoped to the requested task.

## Source Of Truth

- Code is the source of truth when docs and implementation disagree.
- If docs appear stale, call out the discrepancy and offer a docs update.
- Record reusable implementation lessons in `.github/lessons-learned.md` only
  when they are broadly useful for future work.

## Context Management

- Do not load broad docs folders by default.
- Read only the specific docs, source files, or workflow artifacts needed for
  the current task.
- Use `workflow/<PROJECT-123>/` for durable task-local artifacts.
- Each ticket directory should begin with `index.md`, a searchable front door
  containing the ticket ID, title, summary, search terms, related paths, related
  links, and artifact map.

## Workflow Writing

Before creating or updating workflow prose, read the workspace writing style
guide when one is provided. Otherwise, use
`.github/skills/writing-style-guide/SKILL.md`. Apply it while drafting contracts,
plans, codebase scans, handoffs, test/evidence notes, reviews, pull requests,
spike findings, and closeout documents.

Apply the guide as each major Markdown review document is first written, not
only when the user asks for cleanup. This includes substantial proposals and
decision documents as well as workflow artifacts. Before the first save, read
through the actual draft using the guide's editing checklist and rewrite dense
sentences, overloaded task paragraphs and repeated caveats. State shared rules
once; move detailed source/code notes to the linked evidence or scan. A note
saying the guide was read is not evidence that the prose follows it.

Use parallel labeled subpoints when a review section combines several actions,
decisions, checks or questions. Keep comparable items in the same order and
use one action or claim per subpoint. Apply this beyond plans; keep short,
connected explanations as prose when lists would add clutter.

Write so the user can review the document and an agent can act on it:

- Lead with the problem, intended behavior, or current state. Explain what
  changes and why before giving implementation detail.
- Use short, concrete headings and direct sentences. Explain an unfamiliar
  technical term through its effect; keep identifiers exact.
- Preserve the required artifact structure, acceptance criteria, task IDs,
  dependencies, file paths, commands, expected results, evidence links, and
  approval boundaries. Plain language must not remove implementation detail.
- Keep facts, proposals, assumptions, completed work, and unverified checks
  distinct. A style edit must not change scope, decisions, or test results.
- Before saving or handing off, check both readability and meaning against
  the source. Clarify dense prose while preserving required detail. During
  implementation, keep journal entries brief and retain existing audit history.

This check is part of each existing writing step. It adds no approval gate,
mandatory separate agent, or extra workflow artifact. Keep each document's
required shape; a short PR description does not replace a contract's criteria
or a plan's executable checklist.

## Implementation Standards

- Follow existing project conventions before introducing new abstractions.
- Prefer clear, testable code over cleverness.
- Add comments only when they explain non-obvious intent or constraints.
- Avoid unrelated refactors while implementing a ticket.

## Verification

Follow the workspace [E2E automation and test selectors](../AGENTS.md#e2e-automation-and-test-selectors) rules:
do not add or expand Playwright/Cypress e2e tests during feature development.
Preserve existing `data-testid` values and other automation selectors on
replacement elements. If preservation is impossible, flag it immediately and
coordinate notification to the automation team before merge.


- Use the project's established test, lint, typecheck, and build commands.
- When commands are unknown, inspect package scripts, task runners, or existing
  CI config before guessing.
- If a verification command cannot run locally, document why and what evidence
  remains.

## Accessibility And UX

- Prefer semantic HTML and accessible primitives.
- Interactive controls need keyboard support, focus visibility, and accessible
  names.
- Do not rely on color alone to communicate state.
- Keep UI text and controls responsive across expected viewport sizes.

## Code complexity

Keep each function at SonarQube cognitive complexity 15 or less while planning
and writing; don't wait for a scan. Nesting drives the score: each `if`,
ternary, loop, `switch` or `catch` costs 1, plus 1 per enclosing block or callback.

- Return early; keep nesting to two levels.
- One job per function. Split validation, work, failure recovery and result
  shaping into named helpers, and name them in the plan.
- Use sequential `return`s or a lookup map instead of nested ternaries; name
  compound conditions.
- Prefer module-level helpers. In TypeScript, a `function` declaration loses the
  caller's null-check narrowing; use a `const` arrow or pass the value in.
- Apply to code you write or change only.

## Workflow Engine Design (KIT2-001)

- Stage transitions: pull model only — each stage reads `.active-workflow.md`;
  no push via send-keys or agent messages.
- Write guard: read shared state before writing; skip if value already matches.
- Shared rules: live in PROTOCOL.md / AGENTS.md, not duplicated per prompt.
- Policy/procedure split: policy files (≤150 lines) separate from stage prompts.

## Relay Handoff (KIT2-003)

- Raw tmux send-keys from stage prompts: forbidden.
- relay.py with --role Writer|Reviewer: permitted (guarded, receipt-tracked).
- Mode check: read Mode from thread.md relay config before any relay call.
- Mode: manual (default) = no relay calls, identical to pre-KIT2-003 behavior.
- Closeout has no relay block — it ends with Next: User, not Next: Reviewer.
