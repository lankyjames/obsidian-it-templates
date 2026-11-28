---
type: project
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
company:
summary:
poc:
status: planning # planning | active | blocked | completed | archived
progress: 0 # 0-100
priority: medium # low | medium | high | critical
start_date:
due_date:
team: [] # links to team notes, e.g. ["[[Network Team]]"]
aliases: []
tags: [project]
---

# 📌 <% tp.file.title %>

## 🧠 Overview

> What is this project, why does it matter, and what does success look like?

## 🎯 Objectives

- [ ] Define success criteria
- [ ] Identify key deliverables
- [ ] Establish timeline

## 📊 Status

- **Status:** `=this.status`
- **Progress:** `=this.progress`%
- **Priority:** `=this.priority`
- **Due date:** `=this.due_date`
- **Teams:** `=this.team`

### 🚧 Current focus

> What are you actively working on right now?

## 🧑‍🤝‍🧑 Stakeholders

- **Point of contact:** `=this.poc`
- **Internal:**
- **External:**

## 📚 Research

> Link or summarize research findings.

-

## 📝 Notes

> Thoughts, decisions in progress, meeting summaries.

-

## 🏗️ Work log

> Chronological record of what you did.

### <% tp.date.now("YYYY-MM-DD") %>

-

## ✅ Tasks

Tasks written in this note, plus tasks anywhere in the vault that link to it
(for example `- [ ] Order cables 📅 2026-05-01 [[<% tp.file.title %>]]`).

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

> Key decisions and why they were made.

- **Date:**
  **Decision:**
  **Reasoning:**

## ⚠️ Risks / blockers

-

## 🚀 Next actions

- [ ]

## 📂 Linked notes

Every note that links here, most recently changed first.

```dataview
TABLE type AS "Type", file.mtime AS "Last updated"
FROM [[]]
WHERE file.path != this.file.path
SORT file.mtime DESC
```

## 🔗 Related

-
