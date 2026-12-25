# DocxNotebook Distilled Playbook — Visio, Draw.io, Mermaid & C4 (`v2.0.0`)

Distilled reference synthesized from `Visio_Drawio_Mermaid_Part_01_of_01_146urls/00_FULL_PLAYBOOK.md` (**`145` playbook sources**; **`264/265` ready in DocxNotebook DB = `99.6%`**) plus targeted checks of `Visio_&_Diagrams_ALL_SOURCES_FULL_DETAILED.md` and the **`119`-video CSV catalog (`77` EN / `42` AR)**.

---

## 1. Extracted Skill & Pattern Coverage Map

| Pattern | Primary Microsoft / Open Tool | Google / Cloud Equivalent | Skill | Key Sources |
| :--- | :--- | :--- | :--- | :--- |
| Basic Flowchart | Visio (`Basic Flowchart`) | Google Drawings / Lucidchart | `visio-bpmn-org-charts-and-erd` | `[gDkTSoLI-NY]`, `[EuWLS-s5zbY]` |
| Cross-Functional / Swimlanes | Visio (`Cross-Functional Flowchart`) | Lucidchart Swimlanes | `visio-bpmn-org-charts-and-erd` | `[81fGpNBhHPk]`, `[-WCDzjHp1C0]` |
| BPMN 2.0 | Visio / Flowable / EdrawMax | Lucidchart BPMN | `visio-bpmn-org-charts-and-erd` | `[6Juh83sxKkQ]`, `[Eutdbh03W5k]` |
| Data Visualizer (Excel Sync) | Visio Data Visualizer (Excel Add-in) | Sheets Integrations | `visio-data-visualizer-and-data-graphics` | `[BDk_FUuHPzA]`, `[Q6_vop2kHCg]`, `[jT_R17Oqggs]` |
| Org Chart Wizard + Photos | Visio (`Organization Chart Wizard`) | Sheets + Drawings | `visio-data-visualizer-and-data-graphics` | `[6wt4FGjp82c]`, `[vsZoHUlWRKU]`, `[th5b1gVJw5o]` |
| Shape Data & `Color by value` | Visio Data Graphics (HEX + `40%`) | Lucidchart Data Linking | `visio-data-visualizer-and-data-graphics` | `[JHKd6huPH8E]`, `[O-7NqDM4c7s]`, `[Dg1yz2UK-pc]` |
| DFD (Gane-Sarson `4` shapes) | Visio (`Gane-Sarson` Stencil) | Lucidchart DFD | `visio-dfd-floorplans-and-c4-architecture` | `[1g9IES2nfvM]`, `[SRWjSGODBeg]` |
| ERD / UML (`PK`/`FK`) | Visio (`Software and Database`) | Lucidchart / ERD Tools | `visio-dfd-floorplans-and-c4-architecture` | `[UqnNPJywJnM]`, `[hktyW5Lp0Vo]` |
| Scaled Floor Plans | Visio (`Floor Plan` / `Home Plan`) | Lucidchart Floor Plan | `visio-dfd-floorplans-and-c4-architecture` | `[TiOhIPf3hzA]`, `[SAWG8PodUos]`, `[vbDCEIyL5To]` |
| C4 Software Architecture (`4` levels) | `C4-PlantUML` / `draw.io` | Git-versioned `.puml` | `visio-dfd-floorplans-and-c4-architecture` | `[Tf3eNaB-LGs]`, `[n-e1FDAtBuM]` |
| Diagrams as Code (Mermaid) | `draw.io` Mermaid / VS Code | `mermaid.live` / GitHub | `drawio-google-drawings-and-mermaid` | `[BAE7ByhETDw]`, `[hrsyaYWQofg]` |
| AI Text-to-Diagram & MCP | `drawio-mcp` / `antigravity-drawio-mcp` | Gemini / ChatGPT / Copilot | `ai-text-to-diagram-and-drawio-mermaid-automation` | `[wOuMekbRRkI]`, `[ChbHNOm_JpI]`, `[YZ2QvyrvdjI]` |

---

## 2. Key Operational Limits & Verified Formulas

- **OneDrive Visio Storage (Plan 1/2):** `2 GB` baseline (`[uGuOFu8U4ec]`).
- **Visio Online File Cap:** `< 50 MB` `.vsdx` ceiling (target `< 15 MB` via `150 DPI` media compression & splitting `> 12-15` pages).
- **Custom Data Import Wizard:** `5` core steps (`[jT_R17Oqggs]`).
- **AI Diagram Types:** Up to `44` supported types (`[9ayq4Xw5MFs]`).
- **C4 Model Levels:** `4` strict levels (`Context`, `Containers`, `Components`, `Code`) (`[Tf3eNaB-LGs]`).
- **Lucidchart Custom Data Formulas (`[n7pi9Psa4XU]`):**
  - Page rollup: `=SUM(DESCENDANTS., 'Time (mins)')`
  - Pull total onto summary shape: `=PAGE. 'Total Time (mins)'`
- **Dynamic BPMN `Color by value` (`[O-7NqDM4c7s]`):** HEX `#50C878` (Green), `#27E4FF` (Cyan), `#B6A0DC` (Purple), `#F07F00` (Amber) at **`40%` transparency**.
- **Draw.io MCP Server (`[ChbHNOm_JpI]`):** `npx -y drawio-mcp` inside `claude_desktop_config.json` (plus Python `antigravity-drawio-mcp` `[YZ2QvyrvdjI]`).

---

## 3. Top 5 Failure Modes & Exact Fixes

1. **Data Visualizer Refresh Error:** Blank/duplicate `Process Step ID` or mismatched comma counts -> open **Data Checker**, note row #, fix Excel, click **Retry** (`[F7HwLzQFqEY]`).
2. **Org Chart Wizard Failure:** Excel workbook still open & locked -> close Excel completely before clicking **Finish** (`[_58unU7iLWw]`).
3. **`Invalid diagram data` XML Import in Draw.io:** Prose/Markdown fences wrapped around XML -> paste pure `<mxGraphModel>...</mxGraphModel>` only (`[WPjGaspCBL8]`).
4. **Uneditable Mermaid Diagram in Draw.io:** Inserted as `Image` -> delete and re-insert via `Arrange > Insert > Mermaid` choosing **`Diagram`** mode (`[WKjUu1pTyWs]`).
5. **Shape Data Rejects Text Input:** Field `Type` set to `Number` -> right-click shape -> `Define Shape Data` -> change `Type` to `String` (`[JHKd6huPH8E]`).

---

## 4. Reference Capstone Architectures Ready to Build
1. **Employment Requisition & Org Chart System** (`[QJPAW0Fonj8]`, `[6wt4FGjp82c]`): Multi-lane hiring swimlane + Excel Org Chart with `Emp_ID` photos.
2. **Microservices & C4 Architecture Pack** (`[qGsQolMh9zE]`, `[Tf3eNaB-LGs]`): All 4 C4 levels with ports & TCP/HTTPS protocols.
3. **Library & Procurement Database ERD** (`[EuWLS-s5zbY]`, `[hktyW5Lp0Vo]`): `Member`, `Book`, `Author`, `Loan`, junction table, `PK`/`FK`.
4. **Smart Vending Machine BPMN Flow** (`[6Juh83sxKkQ]`): 2-lane pool (`Customer` / `Vending Machine`), XOR gateways, error/out-of-stock paths.

---

## 5. Templates Included in This Repo
- [`../templates/visio_data_visualizer_schema.csv`](../templates/visio_data_visualizer_schema.csv) — Validated 7-column `tblProcess` starter CSV.
- [`../templates/c4_context_starter.puml`](../templates/c4_context_starter.puml) — Balanced C4-PlantUML Level 1 Context diagram.
- [`../templates/enterprise_mermaid_pack.md`](../templates/enterprise_mermaid_pack.md) — 5 enterprise Mermaid diagrams.
- [`../templates/drawio_minimal_starter.drawio`](../templates/drawio_minimal_starter.drawio) — Validated A4 Landscape purchase-approval swimlane XML.
