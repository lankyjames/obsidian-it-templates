# Customization

The templates are deliberately small. Add only what you will keep up to date.

## Optional front matter fields

| Template | Field | Example | Purpose |
|---|---|---|---|
| Tool | `keywords` | `keywords: [sso, saml]` | Extra search terms |
| Tool | `environment` | `environment: prod # prod \| dev \| lab` | Where the tool runs |
| Team | `department` | `department: IT` | Grouping in queries |
| Team | `location` | `location: Head office` | Where the team sits |
| Team | `chat_channel` | `chat_channel: "#it-network"` | Where to reach them |

Quote values that start with `#`, `[` or `{`, otherwise YAML treats them as a
comment, a list or a mapping.

## Optional sections

Quick capture, at the top of a project note:

```markdown
## ⚡ Quick capture

-
```

Common tasks, in a tool note:

```markdown
## 🔁 Common tasks

- How to ___
```

Meeting notes, in a project note:

```markdown
## 📅 Meetings

- [[Project Name - Meeting Notes]]
```

## The `updated` field

Templater fills `created` and `updated` once, when the note is created. Either
update `updated` by hand, or rely on `file.mtime`, which Dataview keeps
current automatically (the "Linked notes" query already sorts by it).

## Keeping it light

A tool note that takes more than a couple of minutes to update is too heavy.
Delete sections you never fill in.
