# Microsoft Visio, Draw.io, Drawings & Mermaid — Agent Skills (`v1.1.0` Experimental)

> **Dual-Platform Standalone Repo (`v1.1.0` — Experimental until user project QA):** Built for **BOTH Microsoft 365 AND Google Workspace** — distilled from **`119` verified YouTube videos (`77` EN / `42` AR)** via `YouTube Data API v3` (metadata & chapters only).

## What's New in `v1.1.0`
- Added mandatory **STOP & ASK 6-Dimension Discovery Gate** inside `visio-diagrams-orchestrator`.
- Expanded all 3 `references/playbook-and-videos.md` runbooks (`>= 4–6 KB` each) with BPMN 2.0 rules, Excel Data Visualizer schemas, Crow's Foot ERDs, Visio `<50 MB` splitting, Arabic RTL mirroring, and troubleshooting tables.
- Added syntax-verified starter templates under `templates/` (5 Mermaid diagrams + valid `.drawio` XML).

## Skills (`3`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`visio-diagrams-orchestrator`](skills/visio-diagrams-orchestrator/SKILL.md) | 6-dim discovery router for Visio (`<50 MB` web cap), draw.io, Google Drawings & Mermaid. |
| 2 | [`visio-bpmn-org-charts-and-erd`](skills/visio-bpmn-org-charts-and-erd/SKILL.md) | Swimlane BPMN 2.0, Excel Data Visualizer Org Charts, Crow's Foot ERDs & `<50 MB` splitting. |
| 3 | [`drawio-google-drawings-and-mermaid`](skills/drawio-google-drawings-and-mermaid/SKILL.md) | Git-versioned Mermaid (`flowchart`/`sequence`/`er`/`state`) & editable `.drawio.svg`/XML workflows. |

## Starter Templates (`templates/`)
| File | Format | Contents |
| :--- | :---: | :--- |
| [`templates/enterprise_mermaid_pack.md`](templates/enterprise_mermaid_pack.md) | Mermaid | 5 valid diagrams: swimlane flowchart, API sequence, Crow's Foot ER, state machine, architecture |
| [`templates/drawio_minimal_starter.drawio`](templates/drawio_minimal_starter.drawio) | XML | Valid `draw.io` A4 Landscape purchase-approval swimlane (`ElementTree` verified) |

## Core Rules & OSS References
Prefer **Mermaid** in Git/Markdown for living software & architecture diagrams; use **Visio / draw.io** for printable BPMN swimlanes (`<50 MB` Visio Online ceiling). Zero unlabeled branches or orphan connectors.

**OSS & Official:** `mermaid-js/mermaid` · `jgraph/drawio`

## Connected 12-Repo Office Ecosystem
See [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) — links to **Excel/Sheets (`28`)**, **PowerPoint/Slides (`27`)**, **Access/SharePoint (`12`)**, plus all 9 standalone dual-platform repos.

## Install (`-Lean`)
```powershell
git clone https://github.com/HusamJad2003/visio-diagrams-agent-skills.git
cd visio-diagrams-agent-skills
.\scripts\install-skills.ps1 -Lean -Force
```

## Guide PDF (EN + AR RTL)
- [`docs/visio-diagrams-agent-skills_Guide.pdf`](docs/visio-diagrams-agent-skills_Guide.pdf) — Illustrated `v1.1.0` EN + native Arabic RTL summary (Visio 50 MB web cap, draw.io/Mermaid parity, 3 skills, starter templates & top verified videos).

## Research Catalog
- [`data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv`](data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv) (`119` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`
