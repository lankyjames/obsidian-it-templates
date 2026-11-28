---
type: team
created: 2026-01-05
updated: 2026-01-05
company: Example Corp
manager: Jordan Placeholder
status: active # active | inactive
aliases: [Helpdesk, IT Support]
tags: [team]
---

# 👥 Service Desk

## 🧠 What they do

> First point of contact for all IT requests and incidents.

## 🎯 Responsibilities

- Ticket triage and first-line support
- Onboarding and offboarding
- Knowledge base articles

## 🔗 What they own

- [[Ticketing System]] (configuration and workflows)
- The knowledge base

## 🤝 How I work with them

- Escalations from end users.

## 🧑‍🤝‍🧑 Key contacts

- Jordan Placeholder (manager)

## ⚠️ Notes

- Staffed on business days, with an on-call rotation for P1 incidents.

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
