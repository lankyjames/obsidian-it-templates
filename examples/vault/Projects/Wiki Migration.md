---
type: project
created: 2026-01-12
updated: 2026-02-03
company: Example Corp
summary: Move the internal wiki to a new self-hosted platform with single sign-on.
poc: Alex Example
status: active # planning | active | blocked | completed | archived
progress: 40 # 0-100
priority: high # low | medium | high | critical
start_date: 2026-01-12
due_date: 2026-04-30
team: ["[[Platform Team]]", "[[Service Desk]]"]
aliases: [Wiki Move]
tags: [project]
---

# 📌 Wiki Migration

## 🧠 Overview

> Replace the ageing wiki with a self-hosted platform. Success: all active
> spaces migrated, old wiki read-only, single sign-on for all staff.

## 🎯 Objectives

- [x] Define success criteria
- [x] Identify key deliverables
- [ ] Establish timeline

## 📊 Status

- **Status:** `=this.status`
- **Progress:** `=this.progress`%
- **Priority:** `=this.priority`
- **Due date:** `=this.due_date`
- **Teams:** `=this.team`

### 🚧 Current focus

> Pilot migration of the Service Desk knowledge base.

## 🧑‍🤝‍🧑 Stakeholders

- **Point of contact:** `=this.poc`
- **Internal:** [[Platform Team]], [[Service Desk]]
- **External:** none

## 📚 Research

- [[Kickoff Meeting 2026-01-14]]

## 📝 Notes

- Export format from the old wiki keeps attachments but loses page history.

## 🏗️ Work log

### 2026-02-03

- Pilot export finished; roughly 300 sample pages imported into the test instance.

### 2026-01-12

- Project created.

## ✅ Tasks

### 🔥 Open

```dataview
TASK
WHERE !completed AND (path = this.file.path OR contains(outlinks, this.file.link))
SORT due ASC
```

### ✅ Completed

```dataview
TASK
WHERE completed AND (path = this.file.path OR contains(outlinks, this.file.link))
SORT completion DESC
LIMIT 25
```

## 🧩 Decisions

- **Date:** 2026-01-14
  **Decision:** Migrate space by space instead of a single cut-over.
  **Reasoning:** Lower risk; teams can validate their own content.

## ⚠️ Risks / blockers

- Large attachments may exceed the import size limit.

## 🚀 Next actions

- [ ] Confirm the attachment size limit with [[Platform Team]] 📅 2026-02-10

## 📂 Linked notes

```dataview
TABLE type AS "Type", file.mtime AS "Last updated"
FROM [[]]
WHERE file.path != this.file.path
SORT file.mtime DESC
```

## 🔗 Related

- [[Ticketing System]]
