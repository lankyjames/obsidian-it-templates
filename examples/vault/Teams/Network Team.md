---
type: team
created: 2026-01-05
updated: 2026-01-05
company: Example Corp
manager: Riley Demo
status: active # active | inactive
aliases: [NetOps]
tags: [team]
---

# 👥 Network Team

## 🧠 What they do

> Design and operate the LAN, WAN, Wi-Fi and firewalls.

## 🎯 Responsibilities

- Switching and routing
- Firewall rules and VPN
- Wireless networks

## 🔗 What they own

- Core switches and firewalls
- Remote access VPN

## 🤝 How I work with them

- Firewall rule requests and change windows.

## 🧑‍🤝‍🧑 Key contacts

- Riley Demo (manager)

## ⚠️ Notes

- Firewall changes only inside announced change windows.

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
