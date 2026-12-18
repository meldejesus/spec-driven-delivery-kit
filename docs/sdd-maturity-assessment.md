# SDD product maturity assessment

Assessed: November 2, 2026.

## Recommendation

**Use Level 3 (Spec-Once) for the assessed work for now, as a conservative classification.** The workflow shows several Level 4 behaviors, but the available evidence does not establish a shared specification maintained across future PRs.

This revises the initial assessment of Level 4. That assessment gave too much weight to local contracts, plans and review records. This is our interpretation of the framework, not an official clarification from its owners, and no Jira fields have been changed.

## Framework

The source is [SDD Product Maturity Levels in Jira](https://elsevier.atlassian.net/wiki/spaces/SAIP/pages/119603159892482/SDD+Product+Maturity+Levels+in+Jira), page version 1, read November 2, 2026.

| Level | Meaning in the framework |
| --- | --- |
| 1 — No AI Used | Development does not involve AI. |
| 2 — AI-Assisted | AI assists development without a durable specification prepared before coding. |
| 3 — Spec-Once | A specification starts the build but does not remain an actively maintained reference during implementation. |
| 4 — Spec-Anchored | The specification continues to guide development and later work, evolving across PRs as understanding changes. |
| 5 — Autonomous | The specification drives delivery with little human intervention, while appropriate human oversight remains. |

The Jira field applies to epics, stories and tasks. An epic's value cascades to children, which can override it. The page asks teams to tag current and new work; completed historical work does not require retrospective tagging.

## What the current workflow demonstrates

The contract → plan → implement → review process produces persistent requirements before coding. During implementation, we revisit acceptance criteria, record approved amendments, document verification evidence and assess review findings against the contract.

Examples inspected include Adobe visitor details (#7385), Learnify Review (#7379), Daily Practice accessibility (#7399), Vault authentication (#7318), onboarding analytics (#7229), missing onboarding completion events (#7220), syllabus benchmarking (#7157), Log Roll (#7123) and upload-card layout (#7110). Archived records also show these practices for Learnify links (#7045), onboarding-start tracking (#7020) and Speakable schema (#6936).

These records show that specifications are used beyond the initial prompt. However, their presence locally does not by itself demonstrate that the team uses and maintains them after delivery or across subsequent PRs. Follow-up fixes, including #7392 and the Apple Pay PR series, need their connection to the governing specification checked individually.

The initial investigation listed the latest 60 authored monorepo PRs but inspected workflow evidence for selected examples. It was not an individual maturity audit of every historical PR. Do not apply a blanket rating to work whose process has not been checked.

## Why L3 rather than L4 for now

The user's proposed interpretation is that the lasting specification should ship with the code and evolve through later PRs. That provides stronger evidence of Level 4 than private delivery artifacts.

The published definition does not explicitly require specs to live in the repository. A shared, maintained Confluence specification could also support Level 4. The key distinction is whether the specification remains accessible to the team, authoritative for the feature and actively maintained across changes.

Our local workflow exceeds the literal Level 3 description because the specs are not disposable. Nevertheless, Level 4 is not fully demonstrated without that shared, continuing maintenance. Given the choice between L3 and L4, **L3 is the more defensible current tag**, with a note that the process is progressing toward L4. Confirm this interpretation with the framework owner if an official classification is needed.

Level 5 would overstate the current process. Human decisions, approvals, manual findings and corrections remain substantial. Maturity also does not establish that a PR is bug-free or ready to merge; verification and release readiness require their own evidence.

## What would establish L4

1. Publish a concise feature specification with the code, or in another agreed shared location.
2. Link the governing specification from the ticket and PR, including follow-up PRs.
3. Update it when later changes alter behavior, constraints or acceptance expectations.
4. Have reviewers check that the implementation and specification agree.
5. Keep it current after merge so future contributors can use it without reconstructing an agent conversation.

The lasting specification should explain current feature behavior, requirements, constraints and relevant decisions. Temporary task plans, execution logs and agent handoffs can remain local. Publishing every workflow artifact is unnecessary.

For OSMS-19087 and OSMS-19054, the revised recommendation is **L3 for now**, replacing the earlier L4 recommendation. The same conservative approach applies to the other assessed examples unless shared, maintained specification evidence establishes L4 for a particular ticket.
