---
name: visio-dfd-floorplans-and-c4-architecture
description: Gane-Sarson DFD stencils, Software/DB UML & ERD, scaled Metric/US Floor Plans, and C4-PlantUML diagrams.
---

# visio-dfd-floorplans-and-c4-architecture *(v2.0.0 — Production)*

Structured modeling for **Gane-Sarson Data Flow Diagrams (DFD)**, **Software & Database UML/ERD**, **scaled Metric/US Floor Plans**, and **4-level C4-PlantUML software architecture**.

## Core Workflow
1. **Gane-Sarson DFD:** Open `File > New > Software and Database > Data Flow Diagram` and load the **Gane-Sarson** stencil (`4` shapes: `External Entity`, `Process`, `Data Store`, `Data Flow`). Enforce 3 strict rules: every flow carries a **data label**; never connect Entity<->Entity or Store<->Store directly (route through a Process); every Process has >=1 input and >=1 output.
2. **Software / DB UML & ERD:** Separate conceptual entities from physical tables (`PK`/`FK`/`UK`, data types, junction tables for M:N). Use UML Class/Sequence stencils only when documenting concrete code contracts.
3. **Scaled Floor Plans:** Search `File > New > Floor Plan` / `Home Plan`, pick **Metric** (mm/cm/m) or **US Units** (ft/in), set drawing scale before placing walls/doors, enable dimensions to calculate area (sq m / sq ft) accurately, and keep CAD `.dwg` layers flattened (`150 DPI`) if exporting to Visio Web.
4. **C4-PlantUML (`4` Strict Levels):** Model software systems top-down: **Context** -> **Containers** -> **Components** -> **Code**. Use `!includeurl` (or local include) for `C4_Context.puml`, annotate protocols/ports (`http`, `https`, `TCP`), and version `.puml` files directly in Git.

## Arabic RTL Rules
- Keep DFD flow labels concise (add English payload IDs on line 2); on Floor Plans preserve Western numerals (`m²`, `ft²`) and keep north-arrows/scale bars unmirrored.

## Starter Template & Reference
- Ready-to-render C4 Context: [c4_context_starter.puml](../../templates/c4_context_starter.puml)
- Deep rules, stencils, floor plan checklists & video IDs: [dfd-floorplans-and-c4.md](./references/dfd-floorplans-and-c4.md)
