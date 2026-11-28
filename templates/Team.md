---
type: team
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
company:
manager:
status: active # active | inactive
aliases: []
tags: [team]
---

# 👥 <% tp.file.title %>

## 🧠 What they do

> Plain-language description of the team's purpose.

## 🎯 Responsibilities

-

## 🔗 What they own

> Systems, processes or areas they are responsible for.

-

## 🤝 How I work with them

> When and why you work with this team.

-

## 🧑‍🤝‍🧑 Key contacts

-

## ⚠️ Notes

> Quirks, processes, expectations, escalation paths.

-

## 📂 Related notes

Notes whose `team` field points at this team, by link, by name or by one of
the aliases above. See `docs/dataview-queries.md` for how it works.

```dataview
TABLE type AS "Type", status AS "Status"
FROM ""
WHERE team AND file.path != this.file.path AND any(flat(list(team), 3), (t) =>
  (typeof(t) = "link" AND t = this.file.link) OR
  (typeof(t) = "string" AND (lower(t) = lower(this.file.name) OR contains(map(this.file.aliases, (a) => lower(a)), lower(t)))))
SORT type ASC, file.name ASC
```

## 🛠️ Tools they own

```dataview
LIST
FROM ""
WHERE type = "tool" AND owner_team = this.file.link
SORT file.name ASC
```
