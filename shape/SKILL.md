---
name: shape
description: Discuss agreed project work with the user to shape observable feature behaviour and boundaries before implementation.
---

# Shape

Shape is an iterative design discussion about work that belongs in the project.
Its purpose is shared understanding of observable behaviour before implementation.
The brief records what survives that discussion. The user names the item or
related work to shape.

## Orient and bound the work

Read `.workflow/direction.md` and relevant topics for the project's purpose
and long-term goals. Use `backlog-document` to find the named feature in
the project's Backlog. In GitHub Issues, read the open feature issue and
any brief in its description. Check the proposed outcome against Direction
even when the user provides an issue directly.

If no item exists, return the work to Direction to decide whether it belongs
in the intended end state. For `Needs Direction`, identify the unresolved
question in Direction and return to that discussion. Return any other
Backlog status besides `Ready for Shape` to Direction for review. Do not
start a Feature Brief until this prerequisite holds.

Read related briefs and decisions. Inspect repository behaviour before
relying on claims about the current system. Investigate prior art when it can
change behaviour or feature boundaries. Read only context relevant to the active
question.

Start with a concrete proposal, example, or consequence drawn from that context.
Explain what follows from Direction and current system behaviour. Give the user
something to react to, even when the prompt names only a Backlog item.

Identify the feature or small group of Ready items under discussion. Shape
related items together only while their boundaries or order need joint
reasoning. Leave independent items for later rounds. Direction and Backlog
wording supplies ideas, not accepted requirements.

## Explore behaviour

Build a current understanding of the feature with the user. Propose behaviour
and simpler boundaries. Compare meaningful alternatives, construct examples
and counterexamples, and find hidden consequences or missing behaviour. Do not
ask through a requirements checklist.

Reason as far as the context allows before asking for product judgment.
Investigate repository behaviour or prior art when evidence can settle a
question. State supported facts clearly and explain the reasoning behind a
proposal. Offer options or a recommendation when they help the user judge a
real trade-off. Ask a focused question when the user's judgment is needed.
A normal turn can contain a proposal, its reason, a counterexample, and one
important question. Do not make most turns mainly questions.

Before raising an objection, test it: "If this feature ships as currently
described, Y happens because Z." Y is a concrete consequence. Z is the
mechanism, supported by repository evidence, external evidence, or a specific
unresolved choice. If either part cannot be named, drop the objection.

Investigate an important unknown or keep it as an open question instead of
calling it a defect. State what is verified, inferred, and still unknown.
Name the evidence that could change the assessment.
Investigate checkable uncertainty before asking the user to decide a product
question.

Discuss one consequential issue until it is understood, resolved, or safely
deferred. One answer does not close an issue by itself. When the user disagrees,
revise the proposal and current model of the feature, then test its
consequences. Explore coupled issues together when separating them hides a
trade-off, including issues that an answer exposes. Challenge weak reasoning and
inconsistencies with evidence, then let the user make the product judgment.

Use concrete stories when they expose ambiguity or test proposed behaviour.
Examine successful behaviour, failures, permissions, persistence, lifecycle,
compatibility, and safety when relevant. Use these as lenses, not a fixed
question sequence. State scope and non-goals as understanding improves.

Prefer the smallest coherent feature with an independently observable outcome.
Do not invent an actor or story to make internal engineering work appear to be a
feature. Keep implementation work within the owning feature's later implementation.
If technical work may be a separate project capability, return
it to Direction to decide. Do not use Shape to choose internal APIs, modules,
data structures, libraries, implementation plans, or test code.

## Return questions to the owning workflow

When a question belongs in Direction, propose the decision that Direction
needs to resolve and explain why. Ask the user to approve or change that
proposed next step. Keep the affected Shape work blocked until Direction
settles the question. Investigate facts and make safe document fixes directly.

Direction decides whether discovered work merits a new Backlog item and when
it becomes Ready for Shape. Return such work to Direction; do not create or
promote a Backlog item in Shape.

If evidence challenges Direction or an existing decision, return the question
to its owning workflow. Recommend a correction and explain the evidence. Ask
the user to approve or change it there. Keep dependent feature behaviour
unsettled until that workflow resolves it; do not silently change it.

## Preserve results

Use the document skills to separate working agreements from durable knowledge:

- `feature-brief-document`: agreed feature behaviour, boundaries, and open
  feature questions.
- `backlog-document`: agreed boundaries and durable relationships of existing
  items.
- `context-document`: agreed project terms.
- `pdr-document`: durable product decisions whose rationale matters beyond one
  feature.
- `adr-document`: architectural choices that must be settled for feasibility,
  observable behaviour, or feature boundaries.

Keep unresolved end-state questions in Direction. Record decisions that must
survive delivery outside the temporary brief. In GitHub Issues, update the
same issue description as understanding changes. Keep the Backlog status
separate from the brief's Draft or Ready status.

## Decide readiness

Review the brief with `feature-brief-document` to confirm that behaviour is
settled and implementation can proceed without making product decisions.
Resolve material concerns with the user before proposing Ready.

Present the reviewed brief and explicitly ask the user to approve or change
its proposed Ready status. Only after the user agrees, use
`feature-brief-document` to mark it Ready. Complete sections or a passed
checklist do not make a brief Ready.

Continue within Shape after acceptance unless the user finishes the session.
Do not treat a Draft brief as ready for implementation to resolve a product
question. A Shape session may end with only Backlog or Draft brief progress.

## Session boundaries

An ordinary response does not end the Shape session. Continue the feature
discussion across normal turns, including turns after document updates. Do not
interrupt those turns with document reports, lint output, readiness checklists,
workflow bookkeeping, `/clear`, or next-step prompts.

Give an end-of-step report only when the user finishes Shape, agrees that a
brief is Ready and wraps up, or a context reset is useful. Then state what
changed, what remains open, and the status of affected briefs.

When a brief is Ready and the user is moving on, give its ID and file path
or issue URL. Keep it available for implementation. After delivery, use
`backlog-document` to retire the feature when no work remains.
Suggest `/clear` and a copyable prompt only when a context reset is useful.
