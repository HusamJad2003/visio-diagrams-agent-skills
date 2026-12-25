---
name: drawio-google-drawings-and-mermaid
description: Git-versioned Mermaid, editable .drawio.svg XML, Google Drawings limits, and Confluence/Jira embedding.
---

# drawio-google-drawings-and-mermaid *(v2.0.0 — Production)*

Code-first **Mermaid** (`flowchart`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`), open-standard **diagrams.net (`draw.io`) XML / `.drawio.svg`**, and **Google Drawings / Confluence / Jira** workflows.

## Core Workflow
1. **Mermaid in Git:** Keep `<= 25-30` nodes per view, quote labels with `()`, `[]`, `{}`, `:`, or `&` (e.g., `A["Validate VAT (15%)"]`), label every branch (`D -->|"Yes"| E`), and avoid using reserved word `end` as a node ID.
2. **Editable `.drawio.svg`:** Save diagrams as `name.drawio.svg` so GitHub/Docs/Slides render crisp vector SVG while reopening recovers every editable shape & connector. Validate XML via `xml.etree.ElementTree.parse(...)` (escape `&amp;`, `&lt;`, `&gt;`).
3. **Confluence, Jira & Slides:** Install the `draw.io diagrams` app for inline Jira/Confluence editing; in Google Docs/Slides prefer the draw.io Drive Add-on or `300%` PNG / SVG over low-DPI screenshots.
4. **Google Drawings Boundary:** Limit Google Drawings to 4-8 box callouts or annotated screenshots. Switch to `draw.io` or Mermaid for swimlanes, ERDs, or multi-page process books.
5. **Visio Migration:** Import `.vsdx` into `draw.io`, save as `.drawio`, then re-check connector glue, theme colors, and Arabic glyph box widths.

## Arabic RTL Rules
- Use `flowchart RL` in Mermaid; set `align=right;whiteSpace=wrap;html=1;` inside `.drawio` shapes with `Cairo`/`Segoe UI`/`Noto Sans Arabic`; verify joined Arabic shaping in the final viewer.

## Hand-Offs & References
- AI Text-to-Diagram, `Insert > Mermaid` editable mode & Lucidchart rollups -> `ai-text-to-diagram-and-drawio-mermaid-automation`
- Starter templates: [enterprise_mermaid_pack.md](../../templates/enterprise_mermaid_pack.md) · [drawio_minimal_starter.drawio](../../templates/drawio_minimal_starter.drawio)
- Deep runbook & video IDs: [playbook-and-videos.md](./references/playbook-and-videos.md)
