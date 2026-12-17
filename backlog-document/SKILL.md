---
name: backlog-document
description: Maintain agreed future features and their readiness for Shape in Markdown or GitHub Issues. Move the Backlog and working briefs to Issues on request.
---

# Backlog

The Backlog retains feature-level future work that the user and model agree is
worth doing. Each item has a path toward Shape and an observable outcome.
Keep one authoritative Backlog for outstanding features. It records their
value, readiness for Shape, and relationships. Shape owns feature behaviour.

## Locate the Backlog

Check `.workflow/github-issues` first. When present, it contains the project's
issue tracker URL, such as `https://github.com/owner/repo/issues`. Use that
tracker even if no feature issues are open. If the marker conflicts with
local work, points to an unclear destination, or access fails, report the
problem and resolve it with the user before writing. Never fall back to a
second Backlog.

Otherwise use `.workflow/backlog.md`. If absent, check for an existing Backlog
elsewhere before creating one. If you find one, show its location and agree
on a migration with the user first. On a new project, create the file with
`# Backlog` during initial Direction setup, even when empty. The presence
of a GitHub remote or unrelated issues does not select GitHub Issues.

## Markdown

Use one section per item. Assign a stable `B-0001` style ID with the next
unused number. Check Git history to avoid reusing deleted IDs. Keep the ID
when the title or status changes.

```markdown
# Backlog

## B-0001: Concise title

- Status: Needs Direction
- Value: Why this work is worth doing.
- Direction: [Relevant topic](direction/topic.md)
- Feature Brief: Relative link, when one exists.
- Relationships: Durable dependency, order, overlap, or group, when relevant.
```

When a Feature Brief exists, link `features/<item-id>/brief.md` once.

## GitHub Issues

Use one open issue per retained feature. Use the feature title as the issue
title and the issue URL as its stable identity. Find existing work before
creating an issue. Identify workflow items by the `Backlog status` field in
the description. Leave unrelated issues and pull requests alone.

```markdown
- Backlog status: Needs Direction
- Value: Why this work is worth doing.
- Direction: [Relevant topic](https://github.com/owner/repo/blob/main/.workflow/direction/topic.md)
- Relationships: Links to related issues, when relevant.
```

Use the actual repository and branch for document links. Shape adds the
Feature Brief below these fields in the same description. Read the current
description before editing. Preserve the brief and unrelated content.
Keep current agreements in the description so readers need no comment history.

## Readiness and relationships

Select exactly one Backlog status. Omit an optional line when it has no value.
For `Needs Direction`, link to the Direction material that holds the unresolved
question. For `Ready for Shape`, keep the Direction link when it gives useful
context. Link a Direction topic document when it explains the item's source
more precisely than the main document. Do not copy the question into the Backlog.

Record only durable dependencies or sequence constraints. Do not record a
transient priority order or the user's active Shape selection.

The status describes whether Direction is sufficiently settled for Shape:

| Status | Meaning |
| --- | --- |
| Needs Direction | We agree this work is worth doing, but consequential Direction questions remain. |
| Ready for Shape | Direction is sufficiently settled for this work to enter Shape. |

`Ready for Shape` does not commit the work to delivery or mean that Direction
is complete. New evidence can return an item to `Needs Direction`. Neither
the brief's status nor an issue's open state sets readiness for Shape.

When an existing item uses `Unclear`, `Framed`, or `Understood`, review whether
the work still merits a Backlog item. Set its new status from its current
Direction, not from a direct marker translation.

## Ownership and content

Direction owns item creation and readiness for Shape. Add an item only after
Direction establishes why the feature exists, how it fits the intended end
state, and user agreement that it is worth retaining. Do not add items while
exploring possibilities. Shape may propose a split or new item, but Direction
decides whether to retain it and when it is Ready for Shape.

Do not use the Backlog for open Direction questions, research tasks, architecture
tasks, or internal engineering work without its own observable outcome. Keep
refactors, helper work, module changes, migrations, and implementation steps
within the owning feature's later implementation. Return a possible
separate technical capability to Direction for discussion.

Keep feature behaviour in the Feature Brief. Do not repeat it in the Backlog
fields. For a `Ready for Shape` item, use `feature-brief-document` to record
useful behavioural understanding as a Draft.

## Move to GitHub Issues

Switch only when the user chooses to move the Backlog and confirms the
destination. A size limit alone never triggers migration. Keep Direction,
References, Context, and decision records in Git.

1. Inventory outstanding items, their briefs, and links to them. Check access
   and confirm that the destination audience may see the content.
2. Match each item to an existing issue or create one. Keep its original ID
   in a `Backlog ID` field so a retry can find it. Preserve value, readiness,
   and the full brief with its own status. Do not create missing briefs.
3. Update issue relationships and replace local links with GitHub URLs.
   Read back each issue and verify its content and links. If any transfer
   fails, report partial progress and keep Markdown authoritative. Resume
   from the existing issues.
4. After verification, update incoming links in repository documents, write
   the tracker URL to `.workflow/github-issues`, and remove the migrated
   Backlog and brief files in one change. Keep no local copies or issue
   index. Check the remaining workflow files.

## Maintenance

Shape may update existing items when their agreed boundaries or relationships
change. Keep partially delivered work open. When delivery leaves no work or
the user drops a feature, first preserve lasting decisions and terms in their
own records. Update affected links and relationships.

- Markdown: delete the item and its brief together. Keep the Backlog file
  even when empty. Git preserves history.
- GitHub Issues: close delivered features as completed and dropped features
  as not planned. Leave the description intact as history.

## Size and validation

Aim for 20–50 words in the Backlog fields, with an 80-word hard limit.
Count the Feature Brief separately. The 1,800-word limit applies only to
`.workflow/backlog.md`. Remove stale or duplicate entries and repeated
detail first. If genuine work still exceeds the limit, discuss moving to
Issues rather than discarding it.

Invoke `concise-prose` before writing or revising the Backlog. Apply its
principles and run `prose-check` as described there. Use
`workflow-document-check` after local workflow edits. For issues, check
authored prose on stdin and verify the saved state, fields, links, and word
limits directly. Check that every item has a stable identity, one Backlog
status, and a clear reason to retain the work.
