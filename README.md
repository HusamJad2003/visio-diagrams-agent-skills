# Microsoft Visio, Draw.io, Drawings & Mermaid — Agent Skills (`v1.0.0` Experimental)

> **Dual-Platform Standalone Repo (`v1.0.0` — Experimental / Preview):** Built to work seamlessly across **BOTH Microsoft 365 AND Google Workspace** — distilled from **`119` verified YouTube videos (`77` EN / `42` AR)** via `YouTube Data API v3` (metadata & chapters only).

## Skills (`3`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`visio-diagrams-orchestrator`](skills/visio-diagrams-orchestrator/SKILL.md) | Router for Microsoft Visio (50 MB web cap), diagrams.net (draw.io), Google Drawings & Git-native Mermaid. |
| 2 | [`visio-bpmn-org-charts-and-erd`](skills/visio-bpmn-org-charts-and-erd/SKILL.md) | Swimlane BPMN, Org Charts, ERD schematics, labeled Yes/No decision branches & <50 MB Visio web splitting. |
| 3 | [`drawio-google-drawings-and-mermaid`](skills/drawio-google-drawings-and-mermaid/SKILL.md) | Git-versioned Mermaid (flowchart/sequence/ER/state) & draw.io XML diagrams synced cleanly inside Markdown & Slides. |

## Core Rules & OSS References
Prefer **Mermaid** in Git/Markdown for living software & architecture diagrams; use **Visio / draw.io** for printable BPMN swimlanes (`<50 MB` Visio Online ceiling!). Zero unlabeled branches or orphan connectors.

**OSS & Official:** `mermaid-js/mermaid` · `jgraph/drawio`

## Connected 12-Repo Office Ecosystem
See [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) — links to **Excel/Sheets (`28`)**, **PowerPoint/Slides (`27`)**, **Access/SharePoint (`12`)**, plus all 9 standalone dual-platform repos!

## Install (`-Lean`)
```powershell
git clone https://github.com/HusamJad2003/visio-diagrams-agent-skills.git
cd visio-diagrams-agent-skills
.\scripts\install-skills.ps1 -Lean -Force
```

## Guide PDF (EN + AR RTL)
- [`docs/visio-diagrams-agent-skills_Guide.pdf`](docs/visio-diagrams-agent-skills_Guide.pdf) — 2-page EN + native Arabic RTL summary (Visio 50 MB web cap, draw.io/Mermaid parity, 3 skills & top verified videos).

## Research Catalog
- [`data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv`](data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv) (`119` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`
