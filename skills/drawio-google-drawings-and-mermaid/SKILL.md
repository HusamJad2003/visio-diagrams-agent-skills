---
name: drawio-google-drawings-and-mermaid
description: Git-versioned Mermaid and draw.io XML diagrams synced cleanly inside Markdown and Slides.
---

# drawio-google-drawings-and-mermaid *(v1.1.0 — Experimental)*

Code-first **Mermaid** (`flowchart`, `sequence`, `erDiagram`, `stateDiagram-v2`, `architecture`), editable **diagrams.net (`draw.io`) XML**, and **Google Drawings** workflows.

## Core Dual-Platform Rules
- **ALWAYS** quote Mermaid labels containing `()`, `[]`, `:`, or `&`, keep graphs `<= 25–30` nodes per view, and validate XML well-formedness on `.drawio` files (`ElementTree` check!).
- **NEVER** store unversioned PNG screenshots as the sole source of truth when Mermaid/XML source can live beside docs in Git.
- **Arabic RTL:** Use `flowchart RL` in Mermaid, verify HarfBuzz shaping in the target renderer, and set explicit `align=right` / `dir="rtl"` inside `.drawio` HTML labels.

## Full Reference
- [playbook-and-videos.md](./references/playbook-and-videos.md) — Mermaid syntax cheat sheet, draw.io XML/SVG hygiene, Google Drawings limits, Slides/Markdown embedding & videos.
- Ecosystem Index: [`../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)
