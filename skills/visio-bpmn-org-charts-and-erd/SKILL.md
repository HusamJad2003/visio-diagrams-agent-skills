---
name: visio-bpmn-org-charts-and-erd
description: Swimlane BPMN 2.0, Org Charts, Crow's Foot ERDs, body-glue connectors, and <50 MB Visio splitting.
---

# visio-bpmn-org-charts-and-erd *(v2.0.0 — Production)*

Production standards for **BPMN 2.0 swimlanes**, **Org Charts**, **Database ERDs**, connector hygiene, and **Visio Online `<50 MB` splitting** across Microsoft Visio and `draw.io`.

## Core Workflow
1. **BPMN Setup:** Start with `File > New > Cross-Functional Flowchart` (or `Basic Flowchart`, Metric/US Units). Configure `Design > Page Setup > Size` and toggle `View > Grid` for alignment (`Design > Themes` for cohesive colors).
2. **Swimlanes & Events:** Exactly 1 Start Event, verb-noun Tasks inside **one** owner role lane (never personal names), XOR Gateways with `>= 2` labeled outgoing branches (`Yes`/`No`), matching AND splits/joins, and explicit End Events.
3. **Connectors & Alignment:** Glue connectors to the **shape body** (never edge ports!) so arrows stay straight and auto-re-route when moved. Align via `Home > Arrange > Align` and `Position > Distribute Horizontally / Vertically`.
4. **Org Charts & ERDs:** Use `File > New > Organization Chart Wizard` (close Excel before `Finish`!). For ERDs, resolve M:N relationships via junction tables, mark `PK`/`FK`/`UK`, and state notation (`Crow's Foot` vs `Chen`).
5. **Print & `<50 MB` Web Cap:** Audit `visio/media/` inside renamed `.vsdx` -> `.zip`, compress rasters to `150 DPI`, keep files `< 50 MB` (`<= 12-15` pages), and export via `Design > Size > Fit to Drawing` -> `File > Export > PDF`.

## Arabic RTL Rules
- Set `View > View Direction > Right-to-Left` in Visio; place Start on the **right**, flow arrows left, role headers on the **right** edge, widen boxes `+20%`, and use `Segoe UI`, `Cairo`, or `Tajawal`.

## Hand-Offs & References
- Excel bidirectional table sync & Color by value -> `visio-data-visualizer-and-data-graphics`
- Gane-Sarson DFD & C4 software architecture -> `visio-dfd-floorplans-and-c4-architecture`
- Deep runbook & video IDs: [playbook-and-videos.md](./references/playbook-and-videos.md)
