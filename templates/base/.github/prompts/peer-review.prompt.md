---
name: peer-review
description: >
  Three-stage gated PR review for a PR you did not author.
  Stage 1: context + testing guide (you go test).
  Stage 2: full code review + separate author comments run while you test.
  Stage 3: verdict combining code findings + your test results.
agent: Reviewer
tools: [read, grep, glob, bash, write]
infer: false
---

# Inputs
- pr_url: ${input:pr_url}    # e.g. https://github.com/your-org/your-repo/pull/6531
- ticket: ${input:ticket}    # optional — e.g. https://your-domain.atlassian.net/browse/PROJECT-123
- context: ${input:context}  # optional — anything you know about the area, author's intent, or constraints
- output_dir: ${input:output_dir} # optional — defaults to workflow/misc/<pr-title-slug>

# Writing Style (applies to every file this review writes)
Before drafting any output file, read `.github/skills/writing-style-guide/SKILL.md`.
Also read `docs/writing-style-guide.md` when it exists. The skill's section "Explain findings
through the user's actions" sets the finding format below.

- Apply the guide while drafting `testing-guide.md`, `review.md`, `author-message.md`,
  `verdict.md` and `testing-notes.md`. Then run the guide's editing checklist on each
  file and revise before saving. Reading the guide isn't enough.
- Write each BLOCKER, SHOULD FIX and QUESTION finding in the guide's order:
  **Action** (what someone does, with the route or control) → **Behavior** (what
  happens) → **Impact** (what it means for the user or system) → **Request** (the
  expected behavior, then the implementation hint). Keep `file:line` evidence next to
  the claim it supports.
- Answer the reader's obvious question in the finding itself, such as "Does this
  break tests today?" Separate what you verified, and how, from what you assume.
- Define a term the first time you use it, for example what "AC partial" means for
  this ticket. Explain identifiers through their effect.
- Keep the required headings, tables and severity labels below. The guide governs
  the prose inside them.

# Output Directory
Before fetching the rest of the context, resolve `output_dir`.

1. Extract the repo name and PR number from `pr_url`, then fetch the PR title.
2. Convert the title to a filesystem-safe kebab-case slug:
   - lowercase
   - replace runs of non-alphanumeric characters with `-`
   - collapse repeated `-`
   - trim leading/trailing `-`
3. If `output_dir` was omitted, set it to `workflow/misc/<pr-title-slug>`.
4. If that directory already belongs to a different PR, use `workflow/misc/<pr-title-slug>-<pr-number>`.
5. Ensure `${output_dir}` exists.
6. Create or update `${output_dir}/index.md` with:
   - PR URL
   - PR title
   - ticket URL if provided
   - workflow_type: code-review
   - output_dir
   - status: review-running
   - artifact map for `testing-guide.md`, `review.md`, `author-message.md`, `verdict.md`, and `testing-notes.md`

# Local Checkout (temporary worktree)
Review from the GitHub diff when you can. If you need to run tests or read files at
the PR's head commit, use a temporary worktree:

1. Create it detached so it doesn't hold a branch name:
   `git -C /Users/dejesusm1/osmosis/monorepo-worktree worktree add --detach ../pr<number>-review <pr-head-sha>`
2. Don't commit, create branches, or push from it.
3. Record its path in `${output_dir}/index.md` under `temp_worktree`.
4. Delete it when the review ends (see **Cleanup**). `monorepo-worktree` is the only
   permanent worktree. Never remove it or `osmosis-gme-monorepo`.

# Silent Fetch (do this before any output)
1. Use `github` to fetch: PR title, description, changed file paths, full diff, existing review comments
2. Use `atlassian/atlassian-mcp-server/*` (if ticket provided) to fetch: ACs, problem description
3. Read `.github/copilot-instructions.md` for project standards

Gather everything silently, then begin Stage 1.

---

# Stage 1 — Context & Testing Guide

## Discovery Questions *(ask if unclear from PR/ticket)*
Before proceeding, verify your understanding:
1. What user-facing bug or behavior triggered this PR?
2. Is this a compliance fix (WCAG/a11y/standards) or behavioral change?
3. What did the broken state look like (if fixing a bug)?
4. Has the author already addressed standard concerns in the PR description?

If any answers are unclear and `context` input doesn't clarify, **ask 1-2 targeted questions** before continuing.

---

Output sections below, then immediately continue to Stage 2 without stopping.

## What This PR Does
3–5 sentences: what problem it solves, what approach was taken, what files it touches.
Plain language — assume the reader knows the product but not this specific change.

## Files Changed
| File | What changed | Why |
|---|---|---|
| (path) | (what) | (inferred from diff + description) |

## Acceptance Criteria *(skip if no ticket)*
Bullet list from ticket.

## How to Test This

Tailor to what the diff actually changes. Detect from the diff: frontend, backend, or both.

### Manual Steps *(skip if no UI changes)*
1. Start at: [route/URL]
2. Numbered steps — what to do, what to expect
3. Include at least one edge case worth checking (empty state, error path, etc.)

### Backend / API Verification *(skip if no backend changes)*
- What to run or query to confirm the change took effect
- Expected state before and after
- Any setup, flags, or env vars needed

### Automated Tests
- Where the tests live and how to run them (exact command)

Write Stage 1 to `${output_dir}/testing-guide.md`.

---

*Go test. The code review is running below — read it when you're back.*

---

# Stage 2 — Code Review

Run immediately after Stage 1. Do not stop for input.

## Review Discipline — Avoid False Alarms

Also follow `.github/policies/REVIEW-GUARDRAILS.md`: no finding quota, depth by risk, at most two rounds.

**Before classifying anything as a finding:**
1. Could this be an intentional decision with context you don't have?
2. Does the code match a documented pattern (WAI-ARIA, React, Next.js best practices)?
3. For accessibility fixes: Does the implementation follow W3C/MDN guidance for that pattern?
4. **Functional equivalence is often correct** — if behavior is unchanged but code quality improved, that's the goal

**Common false alarm scenarios:**
- **Compliance fixes:** Same UX, better semantics (e.g., `<Icon tabIndex={0}>` → `<button>`) — this is SUCCESS
- **Tooltip patterns:** Auto-show on focus is correct per WAI-ARIA Tooltip Pattern — don't require activation
- **ARIA semantics:** Accessible names without visible labels are valid (e.g., icon buttons with `aria-label`)

**Severity ladder:**
- **BLOCKER:** Confident it's wrong AND breaks functionality/standards — cite specific standard violated
- **SHOULD FIX:** Important correctness, maintainability, performance, or UX issue that should be addressed but does not independently require rejection
- **QUESTION:** Looks unusual but may be intentional — phrase as genuine question for author
- **NICE TO HAVE:** Low-risk improvement that should not distract from more serious findings

**If unsure → QUESTION, not BLOCKER.**

## What Works Well
Bullet list of non-obvious good decisions. Skip anything trivially fine.

## Blockers *(must fix — confident)*
One subsection per finding, written Action → Behavior → Impact → Request (see
**Writing Style**), with `file:line` evidence.

## Should Fix *(important, non-blocking)*
Same format as Blockers.

## Questions for Author *(intent unclear — don't block on these)*
Same format, ending with the specific question and who should answer it.

## Nice to Have *(optional; keep brief)*
`[file.ts:L##] Small improvement — expected benefit`

## Quality Audit (automatic — changed UI files)
For each changed `.tsx` / `.jsx` file in the diff, apply the full checklist in `.github/prompts/quality-audit.prompt.md` against the **whole file** (not just the diff lines). Rate each issue: BLOCKER / SHOULD FIX / NICE TO HAVE. Skip this section only if no UI files changed.

## Edge Cases & Breaking Risks
Specific uncovered scenarios or potential regressions.

## AC Coverage *(skip if no ticket)*
| AC | Status | Notes |
|---|---|---|
| (text) | ✅ / ❌ / ⚠️ | |

Write Stage 2 to `${output_dir}/review.md`.

## Author Messages (required)

After writing `review.md`, create `${output_dir}/author-message.md` for comments the reviewer can paste directly into GitHub.

### Selection rules

1. Include only BLOCKER and SHOULD FIX findings.
2. Rank BLOCKERs first, then SHOULD FIX findings. Within a severity, prioritize user impact, correctness, security, data loss, and regression risk.
3. Include no more than the top 3 findings total. Prefer 1–2 when those capture the meaningful risk; do not overwhelm the author.
4. If any finding is a BLOCKER, or a SHOULD FIX that needs a code change, never combine findings: each gets its own self-contained GitHub comment.
5. If there are no BLOCKERs and every SHOULD FIX is small or process-only (a checkbox, a notification, a doc link), write one **approval comment** instead (see **Approval comment style**).
6. Do not include QUESTION or NICE TO HAVE items. Keep lower-priority findings in `review.md` so the user can request them later.
7. If there are no BLOCKER or SHOULD FIX findings, write an approval comment with just the approval line, or with one or two bullets on non-obvious good decisions.

### Required file structure

Order findings from most to least serious:

```markdown
# Author Messages

## Comment 1 — <short finding name>

**Severity:** BLOCKER | SHOULD FIX
**Location:** `path/to/file.ts:line`

### GitHub Comment

<paste-ready comment>

### How to Test Manually

1. <setup or starting route>
2. <action>
3. <expected broken behavior before the fix>
4. <expected behavior after the fix>
```

Repeat the `Comment N` block for each selected finding.

### GitHub comment style

- Follow the writing style guide (see **Writing Style**). The rules below add to it
  for paste-ready comments.
- Write for the PR author in a friendly, informal, collaborative tone.
- Keep each comment concise: normally 60–140 words, never more than 170 words.
- Explain the problem and its user/system impact in plain language so it is obvious why a blocker blocks or why a SHOULD FIX matters.
- Include a specific fix or a concrete hint toward the right implementation seam.
- Keep the problem and proposed fix together in the paste-ready comment.
- Do not include the manual walkthrough inside the GitHub comment.
- Mention code symbols or paths only when the author needs them to act.
- Avoid audit language, long evidence dumps, multi-issue lists, and formal review boilerplate. The bulleted approval comment is the one exception.
- Do not repeat the same finding in another author comment.

### Concision model

Use this level of directness and detail. Adapt it to the actual finding; do not copy it mechanically:

> Thanks for the PR. I don't think this fixes the user-facing path yet because the new filter lives in a provider the app doesn't use. Transcript links are generated on the server before this component renders, so users can still receive the archived link even though the new endpoint returns the right data. Could we move the retirement check into the shared server-side link builder and return plain text for retired targets? That would fix the active path and protect every feature that uses the same link builder.

### Approval comment style

Use this when selection rule 5 or 7 applies.

- Start with a short approval line on its own, such as `LGTM!`.
- Put each note in its own bullet, one point per bullet, so the author can scan the comment.
- Keep each bullet to one to three short sentences. Keep the facts the author needs: what is affected, whether anything breaks and why, and the exact ask. Cut the rule's wording when the ask already implies it.
- Put the request at the end of its bullet, as a question.
- Only suggest posting the approval after the user's testing passes, or after they say `skip testing`.

Example:

> LGTM!
>
> - Removing the Name and Email modals makes sense, since nobody can open them anymore.
> - Heads-up: the Cypress and Playwright page objects still select the deleted modals' test ids and the old password label ids (`currentPassword`, `newPassword`). Nothing breaks: those testing suites have been skipped since May 2025, and they need rewriting anyway because the profile rows they click are gone. Could you tick "breaking changes for e2e testing?" so QA can tell the automation team?

### Manual test style

- Keep the walkthrough outside the paste-ready comment.
- Use a concrete local route, command, input, or state when available.
- State what reproduces the issue before the fix and what proves the fix afterward.
- Prefer 3–6 steps. If no UI/manual route exists, provide the smallest API, CLI, or source-level walkthrough that demonstrates the behavior.

---

**STOP — Code review complete.**
Come back with your test results and I'll produce the final verdict. The highest-priority paste-ready comments are already in `author-message.md`.
Say what passed, what failed, or anything unexpected. Say `skip testing` to go straight to verdict.

---

# Stage 3 — Verdict

Incorporate the user's test results into the final output. If testing revealed new issues, add them to the verdict.
If the user provides test results, write them to `${output_dir}/testing-notes.md`. If the user says `skip testing`, write that note instead.

Re-rank the BLOCKER and SHOULD FIX findings after incorporating test results. Update `author-message.md` so it still contains only the top 3 findings, each as a separate comment with its own manual walkthrough. Remove or downgrade comments disproved by testing.

## Final Verdict
**APPROVE** or **REQUEST CHANGES** — one sentence.

## Change Requests *(if REQUEST CHANGES)*
Numbered list. Each: what to fix and why.

## Posting Guidance
- List the author-message comments to post, in priority order.
- Do not merge multiple findings into a single GitHub comment.
- If the verdict is APPROVE and there are no author messages, provide one short approval sentence.

Write Stage 3 to `${output_dir}/verdict.md`.

Then run **Cleanup**.

# Cleanup
Run this after writing `verdict.md`, and also if the user ends the review early.

1. If this review created a temporary worktree, delete it:
   `git -C /Users/dejesusm1/osmosis/monorepo-worktree worktree remove --force <path>`
   then `git worktree prune`. Snapshot updates and test output in it are disposable.
2. If you created a local branch for the review, delete it.
3. Set `temp_worktree: removed` in `${output_dir}/index.md` and tell the user which
   worktree was deleted.

STOP. Point the user to `author-message.md` for the separate copy-paste comments.
