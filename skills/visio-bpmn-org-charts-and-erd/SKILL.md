---
name: visio-bpmn-org-charts-and-erd
description: Swimlane BPMN, Org Charts, ERD schematics, Yes/No branches, and <50 MB Visio web splitting.
---

# visio-bpmn-org-charts-and-erd *(v1.1.0 — Experimental)*

Enterprise **BPMN 2.0 swimlanes**, **Org Charts**, **Database ERDs**, labeled decision branches, and **Excel Data Visualizer** automation in Visio & draw.io.

## Core Dual-Platform Rules
- **ALWAYS** label every Gateway/Decision branch (`Yes`/`No`, `Approved`/`Rejected`, or exact guard condition), assign every Task to **one** owner lane, and split Visio Web files under **`50 MB`**.
- **NEVER** mix conceptual ERD entities with physical FK/index syntax without labeling notation (`Crow's Foot` vs `Chen`), leave orphan connectors unglued, or skip Start/End events.
- **Arabic RTL:** Order horizontal BPMN flow right-to-left (`Start` right → `End` left), widen boxes +20% for connected Arabic labels, and align role headers on the right edge.

## Full Reference
- [playbook-and-videos.md](./references/playbook-and-videos.md) — BPMN 2.0 checklist, Org Chart Excel import schema, Crow's Foot ERD rules, Visio `<50 MB` splitting & troubleshooting.
- Ecosystem Index: [`../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)
