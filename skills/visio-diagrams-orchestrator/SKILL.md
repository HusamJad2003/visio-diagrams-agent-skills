---
name: visio-diagrams-orchestrator
description: Brand DNA router and 5 high-impact questions for Visio, draw.io, DFD, C4, Floor Plans, and Mermaid.
---

# visio-diagrams-orchestrator *(v2.1.0 — Production)*

Brand-DNA-first router across **Microsoft Visio**, **`draw.io`**, **Lucidchart**, **Google Drawings**, **C4-PlantUML**, and **Mermaid** (`145` playbook sources / `264/265` DB ready = `99.6%`; `119`-video CSV).

## Step 0 — 1-Line Silent Auto-Inference
Auto-infer language, LTR/RTL direction, print/web format, and WCAG AA contrast — **confirm in 1 line**, never waste questions on them.

## Step 1 — 5 High-Impact Diagram Questions *(skip only if user says "use defaults")*
1. **Decision / Bottleneck:** What single decision, handoff, or failure point must this diagram expose immediately?
2. **Audience Literacy:** Executive boardroom, systems architect, or frontline ops SOP?
3. **Brand Logo & Visual Language:** Share logo/brand asset — inspect visually (`read_file`) + run [`brand_dna_diagram.py`](../../templates/brand_dna_diagram.py) so corners, strokes & colors match the logo!
4. **Single Source of Truth:** Live Excel `tblProcess`/CSV/Git, or one-off manual sketch?
5. **Complexity Cap & Split:** How many nodes/lanes (enforce `<= 15-25` nodes/view, `<50 MB` Visio Online)?

## Skill Routing (`6` Skills)
| Need | Route To |
| :--- | :--- |
| BPMN 2.0 swimlanes, Org Charts, Crow's Foot ERDs, `<50 MB` split | `visio-bpmn-org-charts-and-erd` |
| Excel Data Visualizer, Data Checker, Shape Data, `Color by value` | `visio-data-visualizer-and-data-graphics` |
| Gane-Sarson DFD, UML/ERD, Floor Plans, C4-PlantUML | `visio-dfd-floorplans-and-c4-architecture` |
| Git Mermaid, `.drawio.svg` XML, Google Drawings, Confluence/Jira | `drawio-google-drawings-and-mermaid` |
| AI Text-to-Diagram, `drawio-mcp`, Editable Mermaid, Lucidchart | `ai-text-to-diagram-and-drawio-mermaid-automation` |

## Anti-Spaghetti-Diagram Craft Gate
- Max `15-25` nodes/view; zero unlabeled `Yes`/`No` branches; glue connectors to shape body; mirror Arabic RTL (`flowchart RL` / `View Direction`).

## References
- [playbook-and-videos.md](./references/playbook-and-videos.md) · [DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md](../../docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md)
