# Microsoft Visio, Draw.io, Drawings & Mermaid — Agent Skills (`v2.1.0` Production)

> **Dual-Platform Standalone Repo (`v2.1.0` — Production):** Built for **Microsoft 365, Google Workspace, `draw.io`, Lucidchart, Mermaid & C4-PlantUML** — grounded in **`145` DocxNotebook playbook sources (`264/265` ready in DB = `99.6%`)** plus the **`119`-video YouTube CSV catalog (`77` EN / `42` AR)**.

## What's New in `v2.1.0`
- Added **Brand DNA Diagram Token Engine** [`templates/brand_dna_diagram.py`](templates/brand_dna_diagram.py) — extracts client logo colors & geometry (`sharp` / `balanced` / `rounded`) with WCAG `>= 4.5:1` verification and emits copy-ready **Mermaid `%%{init}%%`**, **`draw.io` style tokens**, and **Visio Data Graphics HEX + `40%` transparency JSON**.
- Upgraded `visio-diagrams-orchestrator` to **1-Line Auto-Inference + 5 High-Impact Diagram Questions + Context Adaptation Matrix + Anti-Spaghetti-Diagram Craft Gate**.

## Skills (`6`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`visio-diagrams-orchestrator`](skills/visio-diagrams-orchestrator/SKILL.md) | Brand DNA gate, 5 high-impact questions & router across all 6 skills. |
| 2 | [`visio-bpmn-org-charts-and-erd`](skills/visio-bpmn-org-charts-and-erd/SKILL.md) | BPMN 2.0 swimlanes, Org Charts, Crow's Foot ERDs, body-glue connectors & `<50 MB` split. |
| 3 | [`visio-data-visualizer-and-data-graphics`](skills/visio-data-visualizer-and-data-graphics/SKILL.md) | Excel->Visio Data Visualizer sync, Data Checker, `Emp_ID` photos, Shape Data & `Color by value`. |
| 4 | [`visio-dfd-floorplans-and-c4-architecture`](skills/visio-dfd-floorplans-and-c4-architecture/SKILL.md) | Gane-Sarson DFD, Software/DB UML & ERD, scaled Metric/US Floor Plans & C4-PlantUML. |
| 5 | [`drawio-google-drawings-and-mermaid`](skills/drawio-google-drawings-and-mermaid/SKILL.md) | Git-native Mermaid, editable `.drawio.svg` XML, Google Drawings & Confluence/Jira. |
| 6 | [`ai-text-to-diagram-and-drawio-mermaid-automation`](skills/ai-text-to-diagram-and-drawio-mermaid-automation/SKILL.md) | Editable `Insert > Mermaid`, Brand DNA styling, AI prompts, `drawio-mcp` & Lucidchart rollups. |

## Starter Templates (`templates/`)
| File | Format | Contents |
| :--- | :---: | :--- |
| [`templates/brand_dna_diagram.py`](templates/brand_dna_diagram.py) | Python | Logo/HEX -> WCAG-verified Mermaid init, `draw.io` style tokens & Visio HEX+40% JSON |
| [`templates/visio_data_visualizer_schema.csv`](templates/visio_data_visualizer_schema.csv) | CSV | Validated 7-column `tblProcess` Excel->Visio Data Visualizer starter |
| [`templates/c4_context_starter.puml`](templates/c4_context_starter.puml) | PlantUML | Balanced Level-1 C4-PlantUML Context diagram |
| [`templates/enterprise_mermaid_pack.md`](templates/enterprise_mermaid_pack.md) | Mermaid | 5 enterprise diagrams (swimlane, sequence, ER, state, architecture) |
| [`templates/drawio_minimal_starter.drawio`](templates/drawio_minimal_starter.drawio) | XML | Valid `draw.io` A4 Landscape purchase-approval swimlane |

## Core Rules & Quick CLI
```powershell
python templates/brand_dna_diagram.py --logo path\to\logo.png --name "Client" --out brand_tokens.md
python templates/brand_dna_diagram.py --primary-hex "#185C37" --geometry sharp
```
Prefer **Mermaid / C4-PlantUML** in Git; **Visio / `draw.io`** for printable BPMN (`<= 15-25` nodes/view, `<50 MB` Visio Online cap). Mirror Arabic RTL (`View Direction > Right-to-Left` / `flowchart RL`).

**OSS & Official:** `mermaid-js/mermaid` · `jgraph/drawio` · `plantuml-stdlib/C4-PlantUML`

## Install (`-Lean`)
```powershell
git clone https://github.com/HusamJad2003/visio-diagrams-agent-skills.git
cd visio-diagrams-agent-skills
.\scripts\install-skills.ps1 -Lean -Force
```

## Docs & Catalog
- [`docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md`](docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md) · [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) · [`docs/visio-diagrams-agent-skills_Guide.pdf`](docs/visio-diagrams-agent-skills_Guide.pdf)
- [`data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv`](data/research_catalogs/visio-diagrams-agent-skills_youtube_catalog.csv) (`119` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`
