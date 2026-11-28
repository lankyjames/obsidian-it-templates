---
type: team
created: 2026-01-05
updated: 2026-01-05
company: Example Corp
manager: Sam Sample
status: active # active | inactive
aliases: [Platform, Infra Platform]
tags: [team]
---

# 👥 Platform Team

## 🧠 What they do

> Run the shared hosting platform, identity services and internal web apps.

## 🎯 Responsibilities

- Virtualization and container hosts
- Single sign-on
- Internal web applications

## 🔗 What they own

- [[Ticketing System]] (hosting only)
- The new wiki platform

## 🤝 How I work with them

- Change requests for new internal services.

## 🧑‍🤝‍🧑 Key contacts

- Sam Sample (manager)

## ⚠️ Notes

- Changes go through the weekly change board.

## 📂 Related notes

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
