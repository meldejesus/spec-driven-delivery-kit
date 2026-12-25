---
name: writing-style-guide
description: Shared writing style guide for clear internal notes, external messages, handoffs, explanations, and process docs. Use directly for writing guidance and as the base style for other writing-oriented skills.
---

# Writing Style Guide

Use this as the shared base style for internal notes, external messages,
handoffs, educational explanations, and process docs.

## Defaults

- Prefer plain language unless the audience is clearly technical.
- Match the audience's need: external partners need decisions and asks; engineers may need exact systems, paths, claims, and error codes.
- Put the main point first, then add only the context needed to act.
- Use the user's wording when it is close, but tighten it for clarity.
- Assume the reader is capable but may be new to the system. Give enough context to understand the decision without reconstructing an earlier conversation.
- Aim for a natural colleague-to-colleague tone. Some informality helps. Avoid ceremonial language, unnecessary jargon and long disclaimers.
- Follow the user's requested format and any required template. Keep the language clear within that structure.

## Sentence Style

- Use direct wording in all prose, whether it appears in a paragraph, bullet, table, or heading. The goal is a clear statement, not a particular format.
- Lead with the fact, action, or decision the reader needs. Cut setup that merely announces what the sentence is about to say.
- Prefer sentences with a clear actor as the subject: `I`, `you`, `we`, `Osmosis`, `Vault`, `NeoID`, `the app`, or `the team`.
- Prefer action verbs over abstract nouns.
- Replace indirect phrases with the action itself: “The team reviews model output” instead of “The team is responsible for carrying out a review of model output.”
- Use concrete statements instead of compressed labels. Replace “benchmark-path readiness” with what the team must build or test and when it must finish.
- Avoid abstract process nouns ending in `-tion` when a verb can state the work directly. Rewrite `implementation` as who implements what, and `integration` as what connects to what. Do not just swap a noun for a verb and leave the action vague.
- Name the actor, the action, and what the action affects. If no clear subject or object can be found, ask whether the phrase adds a necessary fact; cut it if it does not.
- For example, replace “The integration task validates that implementation in the real data flow” with “The team tests that uploaded files pass the required checks before the app saves the learner's chosen topics.”
- Keep exact code identifiers, ticket titles, quotations, and established technical terms such as `prompt injection` when readers need them. Apply the rule to the surrounding prose without changing the meaning or strength of a claim.
- Vary sentence length and structure so the writing sounds natural.
- Break long sentences into shorter ones when a sentence carries more than one idea.
- Avoid stacking many clauses with `which`, `that`, `because`, or `since`.

For example, replace:

> Vault provides a malware scan gate, while additional application protections are the responsibility of the consuming uploader/model integration.

With:

> Vault scans uploaded files for malware. We must check documents for semantic threats before sending them to models.

The improvement comes from stating who does what and removing abstract setup. It works as a paragraph or as separate bullets. Keep any caveat needed to preserve the meaning or strength of the original claim.

### Put the context next to the statement

- Explain what a proposal changes and why. "Use canceled" needs the context that the question concerns spelling. "Keep the others distinct" needs to name the statuses and what keeping them separate means in reports.
- Avoid vague references such as "this is consistent" or "that behavior" when the reader must guess what they refer to. Name the fact or consequence.

## Technical Detail

- Default to non-technical language for mixed or non-technical audiences.
- Use technical names only when the audience needs them to act or verify.
- Define technical terms before relying on them.
- Keep implementation details out of external messages unless they explain a decision, blocker, or ask.
- Do not repeat details the recipient already confirmed unless the detail prevents ambiguity.
- Keep identifiers exact, but explain what they do: "Launch copies `visitor.details` into eVar78, the Adobe reporting field for that text."
- Use a small example when it makes an abstract setting concrete: "Most Recent allocation lets later activity use the user's updated status. If the user changes from trial to paid, later activity should use paid."
- Put deeper background in a linked note when it would interrupt a message. The message must still stand on its own.

## Agreement, Recommendations and Requests

- Say "Agreed—let's ask for classifications" when agreeing with a reviewer's suggestion.
- Say "I recommend…" when introducing a recommendation, and explain the benefit in plain language.
- Ask a specific person a concrete question. Split independent checks into separate sentences or a short list, so the next step is easy to see.

## Explain findings through the user's actions

For review comments and bug explanations, start with what the person does on
the screen. Then describe what happens, explain the impact, and make a clear
request. Include the route or control label when it helps someone reproduce
the behavior.

Use this order when it fits the finding:

1. **Action:** "If you add a secondary email that already belongs to another account…"
2. **Behavior:** State what the backend and page each do. Use short bullets
   when these are easier to compare.
3. **Impact:** Explain what this means for the user. Distinguish misleading
   feedback from an actual data change.
4. **Request:** Ask for the expected behavior in plain language. Put the
   implementation hint afterward, if the author needs it.

For example, replace:

> The API helper ignores the alert payload and resolves the mutation.

With:

> On `/users`, if you add a secondary email that already belongs to another account:
>
> - The backend correctly refuses the change.
> - The page incorrectly says "Email added."
> - The email remains on the other account; it isn't transferred.
>
> The operator receives a success message even though no email was added.
> Could we show the backend's explanation and keep the entered email so the
> operator can correct it?

Keep the same distinction for repeated actions: "Clicking again sends a second
request" is an observed behavior; "the account can receive extra plan time" is
a possible consequence. Do not claim that a mocked duplicate request proves a
real account received double the time. State how the behavior was verified
when that affects the reader's confidence.

Keep detailed manual test steps separate from the paste-ready author comment.
This pattern should make a finding easier to understand, not force every
message into a template or make a minor issue sound more serious.

## Message Shape

Choose paragraphs, bullets, or tables to suit the content. Formatting should support direct language, not substitute for it.

- Distinguish what we know, what we tested, and what we will do next. A proposed check must not read as a passed test.
- Keep each caveat beside the claim it qualifies. Split passages that mix unrelated facts, caveats, and next steps.
- Keep source-by-source notes, tool steps, and duplicate checks in the evidence log. Include them in the reader-facing summary only when they change how the reader should interpret a finding or act.
- Do not reopen an answered question or repeat a caveat unless it affects a decision still to be made. Keep qualifications that prevent an unsupported claim.
- Do not overstate evidence. Missing data in one field does not prove that no events were sent. A value that resembles another product's data does not establish its source. Keep percentages tied to their denominators.
- Do not describe a draft as approved or a planned change as deployed. In a message written for later use, state its sending condition outside the copyable text.
- Keep one answer register for open questions. Link to it from other documents instead of creating competing lists.

See [references/examples.md](references/examples.md) for before-and-after rewrites from a real review.

For external messages, prefer:

```text
<acknowledge or main point>

<short context, only if needed>

<clear ask or next step>
```

For ticket conversation records, timestamp composed outbound messages:

```text
Composed: YYYY-MM-DD HH:mm ET
```

## Apply during the first draft

Use this skill for every major Markdown file the user must review, including
contracts, plans, scans, reviews, proposals and decision documents. Required
technical structure does not exempt the surrounding prose from this guide.

Draft with the reader's decision in mind. Then read the whole draft against the
editing checklist and revise it before its first save or handoff. Break dense
tasks into parallel labeled subpoints: Purpose, Files, Changes and Verify. Use
one concrete action per Changes bullet, not a paragraph packed into a bullet. State common constraints once
and link deeper evidence. Headings and tables help navigation but do not fix
unclear sentences by themselves.

Check that editing preserved requirements, IDs, dependencies, commands, evidence,
uncertainty and approval boundaries. Do not add a separate review gate or a
mandatory style-report file. The result must be readable prose, not a claim that
the guide was consulted.

## Parallel subpoints when they help

Use parallel subpoints when a section combines several actions, decisions,
requirements, checks or open questions that the user needs to compare or review.
Apply this across major workflow review documents, not just plans.

- Give comparable items the same labels and order. For tasks, use Purpose,
  Files, Changes and Verify. For decisions, labels such as Recommendation,
  Reason and Confirmation needed may fit better.
- Keep one action or claim per subpoint. Use the same grammatical form for
  sibling items, such as verbs for actions or questions for open questions.
- Split a long Changes or Verify field into subpoints instead of placing a
  paragraph under a bold label. Preserve dependencies, evidence and caveats.
- Keep short explanations as prose when bullets would add clutter. Do not force
  every section into a template or nest lists without a clear relationship.

Before saving, check whether a dense paragraph would be easier to review as
parallel subpoints. Choose the structure that helps the reader act; formatting
must still use direct, clear sentences.

## Editing Checklist

Before finalizing, check:

1. Is the actor clear?
2. Is the action clear?
3. Can any long sentence become two shorter sentences?
4. Can any technical term be removed, defined, or moved later?
5. Does the message avoid repeating what the recipient already knows?
6. Can a `-tion` process noun become a verb with a clear actor and object, or can the phrase be cut?
7. Can the reader quickly tell what we confirmed, what we tested, and what happens next?
8. Does each sentence state the point directly, or does abstract setup delay it?
9. Is it clear whether we are agreeing, proposing, reporting a fact or asking?
