---
name: visio-data-visualizer-and-data-graphics
description: Excel-Visio Data Visualizer sync, Data Checker, Org Chart Wizard photos, Shape Data, and Color by value.
---

# visio-data-visualizer-and-data-graphics *(v2.0.0 — Production)*

Automate live data-driven diagrams linking **Excel tables** to **Microsoft Visio** via **Data Visualizer**, **Org Chart Wizard**, **Shape Data**, and **Advanced Data Graphics (`Color by value` & Data Bars)**.

## Core Workflow
1. **Excel -> Visio Data Visualizer:** Run `Insert > Get Add-ins > Microsoft Visio Data Visualizer`, pick a layout (`Basic Flowchart > Vertical` or Cross-Functional), populate `Process Step ID`, `Process Step Description`, `Next Step ID`, `Connector Label`, `Shape Type`, `Function`, `Phase`, then click **Refresh**.
2. **Data Checker Repair:** On any refresh error, inspect the error banner -> open **Data Checker** for the exact row number -> fix duplicate IDs, blanks, or mismatched comma counts (`P030,P040` <-> `Yes,No`) -> click **Retry**.
3. **Org Chart Wizard + Photos:** Prepare `Emp_ID`, `Full Name`, `Manager_ID`, `Job Title` (CEO `Manager_ID` blank; text `@` format; zero circular loops). Run `File > New > Organization Chart Wizard`, map photo folder by `Emp_ID`, **close Excel**, then click **Finish**.
4. **Shape Data Fields:** Right-click shape -> `Define Shape Data`. Match `Type` (`String` vs `Number` vs `Currency` vs `List`) to prevent silent text rejection errors.
5. **Dynamic BPMN Coloring:** Select `Data > Advanced Data Graphics > Create Data Graphic...` -> pick `Data field` -> `Displayed as > Color by value`, set HEX codes (e.g., `#50C878`, `#27E4FF`, `#B6A0DC`, `#F07F00`) + **`40%` transparency**, apply to all via `Ctrl+A`, and sync changes via `Data Design > Refresh & Update`.

## Arabic RTL Rules
- Keep `Emp_ID` / `Process Step ID` ASCII/Western tokens; mirror swimlanes right-to-left via `View > View Direction` and verify photo/label alignment after refresh.

## Starter Template & Reference
- Valid CSV schema: [visio_data_visualizer_schema.csv](../../templates/visio_data_visualizer_schema.csv)
- Deep recipes, HEX specs, Data Bars & video IDs: [data-visualizer-and-graphics.md](./references/data-visualizer-and-graphics.md)
