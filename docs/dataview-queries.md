# Dataview queries

All queries are DQL code blocks inside the templates. `this` is the note the
query is in, so the same block works unchanged in every project or team note.

## Tasks that belong to a project (Project template)

```dataview
TASK
WHERE !completed AND (path = this.file.path OR contains(outlinks, this.file.link))
SORT due ASC
```

A task belongs to the project when it is written in the project note itself
(`path = this.file.path`) or when **the task line** links to the project
(`contains(outlinks, this.file.link)`), wherever that task lives:

```markdown
- [ ] Draft the migration runbook 📅 2026-01-28 [[Wiki Migration]]
```

`outlinks` is evaluated per task, so only tasks whose own line contains the
link are collected, not every task in a note that mentions the project
somewhere. A link to a heading (`[[Wiki Migration#Tasks]]`) does not match.

The "Completed" variant uses `completed` and sorts by `completion`, the
`✅ YYYY-MM-DD` date.

Without a `FROM` clause these queries scan the whole vault. That is fine for
typical vaults; in very large vaults add a `FROM` folder filter, for example
`FROM "Projects" OR "Notes"`.

## Linked notes (Project and Tool templates)

```dataview
TABLE type AS "Type", file.mtime AS "Last updated"
FROM [[]]
WHERE file.path != this.file.path
SORT file.mtime DESC
```

`FROM [[]]` means "notes that link to this note". This makes the project note
a hub: meeting notes, research and runbooks show up as soon as they link to it.

## Notes that belong to a team (Team template)

Other notes say which team they belong to with a `team` front matter field.
People write that field in different ways, so the query accepts all of them:

| `team` value in the other note | Matches the team note when |
|---|---|
| `team: "[[Network Team]]"` | the link points to the team note |
| `team: Network Team` | the text equals the team note's file name (case-insensitive) |
| `team: NetOps` | the text equals one of the team note's `aliases` (case-insensitive) |
| `team: ["[[Service Desk]]", "Platform Team"]` | any element matches by one of the rules above |

```dataview
TABLE type AS "Type", status AS "Status"
FROM ""
WHERE team AND file.path != this.file.path AND any(flat(list(team), 3), (t) =>
  (typeof(t) = "link" AND t = this.file.link) OR
  (typeof(t) = "string" AND (lower(t) = lower(this.file.name) OR contains(map(this.file.aliases, (a) => lower(a)), lower(t)))))
SORT type ASC, file.name ASC
```

How it works:

- `list(team)` wraps the value in a list, so a single value and a list are
  handled the same way.
- `flat(..., 3)` flattens nested lists. It also rescues the common YAML
  mistake `team: [[Network Team]]` (unquoted), which YAML reads as a nested
  list containing the text `Network Team`.
- `any(...)` keeps the note when at least one element matches.
- Links are compared with `this.file.link`; plain text is compared with the
  file name and with every alias, all lower-cased.

### Recommendation: use links

Prefer quoted links (`team: "[[Network Team]]"`). They are unambiguous,
clickable, survive renames (Obsidian updates links when a file is renamed) and
also appear in the backlinks pane. Aliases are good for search and quick
typing, but text matches break silently when a team is renamed.

A simpler query is enough if every note uses links:

```dataview
LIST
FROM ""
WHERE contains(flat(list(team)), this.file.link)
```

## Tools a team owns (Team template)

```dataview
LIST
FROM ""
WHERE type = "tool" AND owner_team = this.file.link
SORT file.name ASC
```

Set `owner_team: "[[Team Name]]"` in a tool note.

## Inline fields

Lines such as `` - **Status:** `=this.status` `` render the current front
matter value. They need **Enable inline queries** in the Dataview settings.
