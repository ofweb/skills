# Skills

Workflow, document, and prose skills for Direction and Shape in Silt.

## Where work lives

Start with `.workflow/direction.md`. It tells a fresh agent what the project
is for and where it should go. Direction, References, Context, and decision
records stay in Git throughout the project.

| Feature lifecycle | Markdown (default) | GitHub Issues |
| --- | --- | --- |
| Direction retains a feature | Entry in `.workflow/backlog.md` | Open feature issue |
| Shape records agreed behaviour | `.workflow/features/<id>/brief.md` | Feature Brief in the same issue description |
| Delivery leaves no work outstanding | Delete the entry and brief | Close the issue |

When the project outgrows one file, ask `backlog-document` to move outstanding
features and their briefs to GitHub Issues. The project chooses when to switch.
After migration, `.workflow/github-issues` points to the issue tracker. Agents
use it instead of maintaining a second Backlog in Git.

## Install for Silt

Silt discovers skills from `<repo>/.silt/skills`, `<repo>/.agents/skills`, and
`~/.agents/skills`, and exposes them to every model through `silt_skills` and
`silt_use_skill`.

Install user-wide for all Silt models and projects:

```bash
./install.py
```

This command symlinks every skill in this repository into `~/.agents/skills`,
links `concise-prose/prose-check` into `~/.local/bin/prose-check`, and prunes
stale symlinks that point to removed skills in this repository.

Install into a single project instead:

```bash
./install.py --project /path/to/repo           # links into .silt/skills
./install.py --project /path/to/repo --agents  # links into .agents/skills
```

Verify the installation and prerequisites:

```bash
./install.py --check
```

Remove symlinks created by this repository:

```bash
./install.py --uninstall
```

Pass `--help` to `./install.py` for all options (`--target`, `--bin-dir`,
`--no-prose-check`, `--force`).

## Requirements

- Python 3.10 or newer (used by `install.py`, `prose-check`, and the bundled
  `workflow-document-check` validator).
- [Vale](https://vale.sh/) on `PATH` for `concise-prose`'s `prose-check`
  command.

## Included skills

| Skill | Purpose |
| --- | --- |
| [direction](direction/SKILL.md) | Discuss where a project should go and develop vague ideas before Shape. |
| [shape](shape/SKILL.md) | Shape observable feature behaviour and boundaries before implementation. |
| [direction-document](direction-document/SKILL.md) | Maintain `.workflow/direction.md` and topic documents. |
| [backlog-document](backlog-document/SKILL.md) | Maintain future features and readiness in Markdown or GitHub Issues. |
| [feature-brief-document](feature-brief-document/SKILL.md) | Maintain a working Feature Brief in a file or its feature issue. |
| [context-document](context-document/SKILL.md) | Record agreed project-specific terms in `.workflow/context.md`. |
| [pdr-document](pdr-document/SKILL.md) | Record durable product decisions under `.workflow/decisions/pdr/`. |
| [adr-document](adr-document/SKILL.md) | Record durable architectural trade-offs under `.workflow/decisions/adr/`. |
| [references-document](references-document/SKILL.md) | Keep external sources and relevance notes in `.workflow/references.md`. |
| [concise-prose](concise-prose/SKILL.md) | Apply concise writing principles and run `prose-check`. |
| [workflow-document-check](workflow-document-check/SKILL.md) | Validate `.workflow` Markdown, links, Feature Briefs, and word limits. |

## Tests

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s workflow-document-check/tests
```
