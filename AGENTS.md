# AGENTS.md — `visio-diagrams-agent-skills` (`v1.1.0` Experimental)

Standalone dual-platform skills for **Microsoft Visio, diagrams.net (draw.io), Google Drawings & Mermaid** (Microsoft 365 & Google Workspace).

- **STOP & ASK Gate:** Run the 6-dimension discovery gate inside `visio-diagrams-orchestrator` before drafting any diagram (skip only if user says *"use defaults"*).
- **Rules:** Prefer **Mermaid** in Git/Markdown for living software & architecture diagrams; use **Visio / draw.io** for printable BPMN swimlanes (`<50 MB` Visio Online ceiling). Label every decision branch (`Yes`/`No`); zero orphan connectors; mirror `flowchart RL` for Arabic RTL.
- **Templates:** `templates/enterprise_mermaid_pack.md` · `templates/drawio_minimal_starter.drawio`
- **12-repo ecosystem:** `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
