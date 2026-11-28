---
type: tool
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
category: # software | platform | service | hardware
vendor:
website:
status: active # active | evaluating | deprecated | archived
purpose:
owner_team: # link to the team that owns it, e.g. "[[Platform Team]]"
aliases: []
tags: [tool]
---

# 🔧 <% tp.file.title %>

## 🧠 Overview

> What this tool is and what you use it for.

## 🎯 Use cases

-

## 🛠️ Key notes

> The important things you will forget later.

-

## ⚙️ Configuration / setup

> Anything non-obvious about setup, configuration or environment.

-

## ⚡ Tips / shortcuts

-

## ⚠️ Gotchas / limitations

> The things that will bite you again if you do not write them down.

-

## 🔗 Integrations

- Works with:
  -
- Depends on:
  -

## 📚 References

-

## 📝 Change log

> Only meaningful changes: version upgrades, behaviour changes, migrations.

### <% tp.date.now("YYYY-MM-DD") %>

-

## 📂 Mentioned in

```dataview
LIST
FROM [[]]
WHERE file.path != this.file.path
SORT file.mtime DESC
```
