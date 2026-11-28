# obsidian-it-templates

Lightweight [Obsidian](https://obsidian.md/) note templates for IT work:
**projects**, **tools** and **teams**, connected with
[Dataview](https://github.com/blacksmithgu/obsidian-dataview) queries so that
a project note collects its tasks and related notes, and a team note lists
everything that belongs to it.

## Overview

| Template | Use it for | What the queries show |
|---|---|---|
| `templates/Project.md` | A hub note per project: overview, objectives, status, research, work log, decisions, risks | Open and completed tasks from the note itself and from any task elsewhere that links to the project; every note that links to the project |
| `templates/Tool.md` | Short reference notes about software, platforms and services: what you use it for, setup, gotchas | Notes that mention the tool |
| `templates/Team.md` | What a team does, what it owns, how you work with it | Notes whose `team` field points at the team (by link, name or alias); tools the team owns |

## Why

Project notes tend to turn into static pages that nobody updates, and
"who owns this?" knowledge lives in people's heads. These templates keep each
note short and let Dataview do the linking: write a task in a meeting note,
link it to the project, and it appears in the project's task list; tag a note
with a team, and it appears on the team page.

## Audience

IT professionals (administrators, engineers, project leads) who keep work
notes in Obsidian and want a small, consistent structure without building a
full personal knowledge management system.

## Contents

| Path | Purpose | Testing status |
|---|---|---|
| `templates/Project.md` | Project hub template | **Statically validated**: structure tests pass; queries reviewed, not executed in Obsidian |
| `templates/Tool.md` | Tool reference template | **Statically validated** |
| `templates/Team.md` | Team template with membership query | **Statically validated** |
| `examples/vault/` | Example vault with synthetic notes showing every `team` field style | **Statically validated**: all links resolve; front matter parsed by a strict YAML-subset parser in the tests |
| `docs/requirements.md` | Plugins, settings, installation | n/a |
| `docs/dataview-queries.md` | Every query explained | n/a |
| `docs/customization.md` | Optional fields and sections | n/a |
| `tests/test_templates.py`, `tests/frontmatter.py` | Structural tests and a strict front matter parser (stdlib only) | 17 tests pass |

## Requirements

- Obsidian (desktop or mobile)
- Community plugin **Templater** (required)
- Community plugin **Dataview** (required), with inline queries enabled
- Community plugin **Tasks** (optional, for convenient due-date entry)

The templates use Templater syntax (`<% tp.file.title %>`), not the core
Templates plugin (`{{title}}`). Details: [docs/requirements.md](docs/requirements.md).

## Installation

1. Copy `templates/` into your vault.
2. In **Settings > Templater**, set the template folder to that folder.
3. Optional: map folders to templates with Templater's folder templates
   (for example `Projects` to `templates/Project.md`).

To explore first, open `examples/vault` as its own vault and install Templater
and Dataview there.

## Configuration

Front matter fields are plain YAML. The ones the queries rely on:

| Field | Where | Example |
|---|---|---|
| `team` | any note | `team: "[[Network Team]]"`, `team: NetOps`, `team: ["[[Service Desk]]", "Platform Team"]` |
| `aliases` | team notes | `aliases: [NetOps]` |
| `owner_team` | tool notes | `owner_team: "[[Service Desk]]"` |
| `status`, `progress`, `priority`, `due_date`, `poc` | project notes | shown by inline Dataview fields |

Quote links in front matter (`"[[...]]"`). Optional fields and sections are
listed in [docs/customization.md](docs/customization.md).

## Usage

1. Create a note in `Projects/` and insert the Project template (or let a
   folder template do it). Fill in `summary`, `status`, `team`.
2. Write tasks anywhere and link them to the project:

   ```markdown
   - [ ] Draft the migration runbook 📅 2026-01-28 [[Wiki Migration]]
   ```

   The task shows up under **Tasks > Open** in the project note.
3. Create team notes with aliases, and set `team` in other notes. The team
   note's **Related notes** table lists them.

## Examples

The example vault contains:

- `Projects/Wiki Migration.md`: a filled-in project with tasks, decisions and
  a work log;
- `Notes/Kickoff Meeting 2026-01-14.md`: tasks linked to the project, which
  roll up into it;
- `Teams/`: three teams with aliases;
- `Notes/Firewall Change Window.md` and `Notes/Onboarding Checklist.md`:
  `team` written as a plain-text alias and as a mixed list, both matched by the
  team query;
- `Tools/Ticketing System.md`: a tool note with an owning team.

All names, people, organizations, figures and events in the examples are
invented for illustration.

## Safety

These are passive Markdown files. Templater runs only the `tp.date` and
`tp.file` functions used in the templates; no JavaScript (`<%* ... %>`) or
DataviewJS is used. Review any template before enabling Templater's
"trigger on new file creation" in a vault you share.

## Limitations

- The Dataview queries have been reviewed but not executed by automated
  tests; there is no headless Obsidian to run them. Please report any query
  that behaves differently in your Dataview version.
- Task roll-up matches links on the task line itself; links to headings
  (`[[Project#Section]]`) are not matched.
- Queries without a `FROM` folder filter scan the whole vault; add one in very
  large vaults.
- `updated` is set once at creation; use `file.mtime` for the real
  modification time.
- Template headings use emoji. Remove them if your font or workflow does not
  like them.

## Testing

```sh
python3 -I -m unittest discover -s tests -v
ruff check tests && ruff format --check tests
```

The tests parse every front matter block with a strict parser for the YAML
subset the notes use (key/value pairs, quoted and plain scalars, flow lists,
comments) that rejects anything outside it, then check required keys and
value types, Templater-only syntax
and balanced tags, code fences and basic query syntax, that the team query is
identical in the template, the docs and the example vault, that every wiki
link in the example vault resolves, and that the example vault demonstrates
each supported `team` style. The parser has its own tests for valid and
invalid input. Current result: 17 tests, all passing. CI runs the tests and
`ruff`.

## AI-assisted development

These templates were developed with AI assistance: initial versions were
generated iteratively with an AI assistant from the maintainer's
requirements, then consolidated, refactored, sanitized, and tested by the
maintainer. Review every template before use in your vault.

## License

[MIT](LICENSE)
