---
type: tool
created: 2026-01-08
updated: 2026-01-30
category: platform # software | platform | service | hardware
vendor: Example Software Ltd
website: https://tickets.example.com
status: active # active | evaluating | deprecated | archived
purpose: Request and incident tracking for IT
owner_team: "[[Service Desk]]"
aliases: [Tickets, Helpdesk Tool]
tags: [tool]
---

# 🔧 Ticketing System

## 🧠 Overview

> Where all IT requests, incidents and changes are tracked.

## 🎯 Use cases

- Incident and request tracking
- Change records for the change board

## 🛠️ Key notes

- Queue permissions do not apply retroactively to existing tickets.

## ⚙️ Configuration / setup

- Email-to-ticket address is configured per queue.

## ⚡ Tips / shortcuts

- Saved filters can be shared with a team.

## ⚠️ Gotchas / limitations

- Board filters can hide tickets silently; check the filter before reporting.
- Automation rules can loop if their scope is too wide.

## 🔗 Integrations

- Works with:
  - Single sign-on from the [[Platform Team]]
- Depends on:
  - Email relay

## 📚 References

- Vendor documentation (internal bookmark)

## 📝 Change log

### 2026-01-30

- Upgraded to the vendor's current major release.

## 📂 Mentioned in

```dataview
LIST
FROM [[]]
WHERE file.path != this.file.path
SORT file.mtime DESC
```
