# AGENTS.md — `visio-diagrams-agent-skills` (`v2.1.0` Production)

Standalone dual-platform skills (`6` ultra-lean skills) for **Microsoft Visio, `draw.io`, Lucidchart, Google Drawings, C4-PlantUML & Mermaid**.

- **Brand DNA & 5 High-Impact Questions:** Run 1-line silent auto-inference + the 5 high-impact questions inside `visio-diagrams-orchestrator` before drafting any diagram (skip only if user says *"use defaults"*). Inspect client logo (`read_file`) and run `templates/brand_dna_diagram.py` so node corners, strokes, and WCAG colors match the brand.
- **Routing (`6` skills):**
  - `visio-diagrams-orchestrator` (Brand DNA router + Context Adaptation + Anti-Spaghetti Gate)
  - `visio-bpmn-org-charts-and-erd` (BPMN 2.0, Org Charts, ERD, `<50 MB` split)
  - `visio-data-visualizer-and-data-graphics` (Excel Data Visualizer, Data Checker, Shape Data, `Color by value` + `40%` transparency)
  - `visio-dfd-floorplans-and-c4-architecture` (Gane-Sarson DFD, UML/ERD, Floor Plans, C4-PlantUML)
  - `drawio-google-drawings-and-mermaid` (Mermaid, `.drawio.svg` XML, Google Drawings, Confluence/Jira)
  - `ai-text-to-diagram-and-drawio-mermaid-automation` (Editable Mermaid mode, Brand DNA styling, AI prompts, `drawio-mcp`, Lucidchart rollups, RTL)
- **Core Rules:** Max `15-25` nodes/view; `<50 MB` Visio Online cap; label every decision branch (`Yes`/`No`); glue connectors to shape body; close Excel before Org Chart Finish; mirror Arabic RTL (`flowchart RL` / `View Direction > Right-to-Left`).
- **Templates:** `templates/brand_dna_diagram.py` · `templates/visio_data_visualizer_schema.csv` · `templates/c4_context_starter.puml` · `templates/enterprise_mermaid_pack.md` · `templates/drawio_minimal_starter.drawio`
- **Docs:** `docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md` · `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
