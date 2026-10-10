---
tags: [moc, dream100]
---

# Dream 100 — Map of Content

Method: pick top 100 ICPs (companies or people) we want to work with, study each to the core, then design an automation system for their specific operations. Copy what's already working for people who've solved this before us — don't invent from scratch.

## Folders
- `ICPs/` — one note per ICP, using [[_Template-ICP]]
- `Systems/` — one note per designed system, using [[_Template-System]], diagrams via Excalidraw or Canvas

## Status board (manual until Dataview is installed)
Update this list as ICPs move through stages. Once Dataview plugin is on, replace with a live query:

```dataview
TABLE status, evidence_tier, industry
FROM "Dream 100/ICPs"
SORT status ASC
```

### Researching
- 

### Studied
- 

### System designed
- 

### Contacted
- 

### Client
- 

## Plugins to enable (manual, in Obsidian: Settings → Community plugins → Browse)
- **Dataview** — turns frontmatter into live tables/queries, needed for the status board above
- **Excalidraw** — for system diagrams inside Systems/
- **Smart Connections** (optional, once ICPs/Systems pass ~100 notes) — local semantic search across the vault, closest thing to RAG without standing up a vector DB
