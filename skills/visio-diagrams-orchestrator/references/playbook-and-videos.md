# visio-diagrams-orchestrator — Brand DNA, Context Adaptation & Playbook (`v2.1.0` Production)

Master art-direction, routing, and official platform limits guide for **Microsoft Visio**, **`draw.io`**, **Lucidchart**, **Google Drawings**, **C4-PlantUML**, and **Mermaid** (`145` DocxNotebook playbook sources / `264/265` DB ready = `99.6%`; `119`-video CSV: `77` EN / `42` AR).

---

## 1. Brand DNA Workflow (Zero Generic Blue Diagrams!)

1. **Vision Inspection:** When the user provides a logo or brand reference, inspect it visually (`read_file`) to observe corner sharpness (`sharp` architectural vs `balanced` corporate vs `rounded` modern), stroke weight, and dominant brand hues.
2. **Automated Token Generation:** Run [`../../../templates/brand_dna_diagram.py`](../../../templates/brand_dna_diagram.py):
   ```powershell
   python templates/brand_dna_diagram.py --logo path\to\logo.png --name "Client" --out brand_diagram_tokens.md
   ```
   *(Or pass `--primary-hex "#185C37"` when no logo file exists.)*
3. **Apply Everywhere:**
   - **Mermaid:** Paste generated `%%{init: {'theme':'base', 'themeVariables': {...}}}%%` above the diagram.
   - **`draw.io`:** Apply generated `rounded`, `arcSize`, `fillColor`, `strokeColor`, and WCAG `fontColor` style strings.
   - **Visio:** Paste generated `Color by value` HEX codes at **`40%` transparency** (`Data > Advanced Data Graphics > Create Data Graphic...`).

---

## 2. Context Adaptation Matrix (`5` Core Diagram Contexts)

| Context | Primary Tool | Max Density / View | Visual Language & Motion/Layout | Banned Cliché |
| :--- | :--- | :--- | :--- | :--- |
| **Executive Value-Stream** | Visio / `draw.io` / Mermaid | `5–9` high-level stages + KPI strip | Brand-matched horizontal flow, wide breathing room, bottleneck badge | Dumping 60 operational micro-tasks onto 1 board slide |
| **Compliance BPMN Audit** | Visio `.vsdx` / `draw.io` | `12–20` tasks across `3–5` role lanes | Strict BPMN 2.0 XOR/AND gateways, owner roles, version/owner legend | Unlabeled decision diamonds or personal names in lanes |
| **Cloud C4 Architecture** | `C4-PlantUML` / Mermaid | `1` C4 level per file (`<= 25` nodes) | Clean protocol/port labels (`HTTPS/443`, `TCP`), Git-versioned source | Mixing Context users with SQL table columns on 1 canvas |
| **Office / Home Floor Plan** | Visio (`Floor Plan` Metric/US) | `1` floor/zone per page | Locked drawing scale, `150 DPI` flattened CAD layer, unmirrored north-arrow | Drawing unscaled boxes or mirroring `m²`/`ft²` in RTL |
| **HR Org Chart** | Visio `Organization Chart Wizard` | `<= 25` per page (split by division!) | `Emp_ID` photo mapping, closed Excel source, `A3 Landscape` if dense | Hand-drawing boxes that break on first headcount change |

---

## 3. Anti-Spaghetti-Diagram Craft Gate (Mandatory Before Delivery)

1. **View Cap:** Split any graph exceeding **`15–25` nodes** into Overview + linked Sub-Process / `subgraph` drill-downs.
2. **Straight Orthogonal Flow:** Glue connectors to **shape bodies** (`[_58unU7iLWw]`), align via `Home > Arrange > Align` + `Distribute` (`[EuWLS-s5zbY]`), and order swimlanes to minimize cross-lane jumps.
3. **Zero Ambiguity:** Exactly 1 Start, clear End states, **100%** of decision branches labeled (`Yes`/`No` or guard), zero orphan connectors.
4. **WCAG & Colorblind Safety:** Maintain **`>= 4.5:1`** text contrast on node fills/strokes (`brand_dna_diagram.py` verifies automatically); never rely on red/green fill *alone* — pair status colors with text or icon markers!
5. **Visio `<50 MB` Web Cap:** Audit `visio/media/`, compress images to `150 DPI`, split `> 12–15` pages into linked SharePoint sub-files.
6. **Arabic RTL & BiDi:** `View > View Direction > Right-to-Left` (`[56upl-GYflU]`), `flowchart RL`, `align=right;direction=rtl;`, widen boxes `+20%`, keep `Segoe UI`/`Cairo`/`Tajawal`, isolate Latin acronyms (`API`, `PK`, `FK`).

---

## 4. Full 6-Skill Routing & Official Limits

| # | Skill | Domain |
| :-: | :--- | :--- |
| 1 | `visio-diagrams-orchestrator` | Brand DNA gate, 5 high-impact questions & routing |
| 2 | `visio-bpmn-org-charts-and-erd` | BPMN 2.0 swimlanes, Org Charts, Crow's Foot ERDs, body-glue connectors, `<50 MB` split |
| 3 | `visio-data-visualizer-and-data-graphics` | Excel->Visio Data Visualizer, Data Checker, `Emp_ID` photos, Shape Data, `Color by value` |
| 4 | `visio-dfd-floorplans-and-c4-architecture` | Gane-Sarson DFD, Software/DB UML & ERD, scaled Metric/US Floor Plans, C4-PlantUML |
| 5 | `drawio-google-drawings-and-mermaid` | Git Mermaid, `.drawio.svg` XML, Google Drawings limits, Confluence/Jira embedding |
| 6 | `ai-text-to-diagram-and-drawio-mermaid-automation` | Editable `Insert > Mermaid`, AI Text-to-Diagram, `drawio-mcp`, Lucidchart rollups, RTL |

- **OneDrive Storage (Visio Plan 1/2):** `2 GB` (`[uGuOFu8U4ec]`) · **Visio Online:** `< 50 MB` `.vsdx` · **Custom Import Wizard:** `5` steps (`[jT_R17Oqggs]`) · **AI Diagram Types:** up to `44` (`[9ayq4Xw5MFs]`) · **C4 Levels:** `4` (`[Tf3eNaB-LGs]`).

---

## 5. Top Verified YouTube Videos
- `[gDkTSoLI-NY]` — Microsoft Visio - Tutorial for Beginners in 13 MINUTES! (*Skills Factory*, `503,353`v, `EN`)
- `[Eutdbh03W5k]` — The Only BPMN Tutorial You Will Ever Need To Watch (`316,556`v, `EN`)
- `[6Juh83sxKkQ]` — BPMN diagram tutorial (*Lucid Software*, `88,682`v, `EN`)
- `[BDk_FUuHPzA]` — Creating a Process Diagram in Visio from Excel 2023 (`47,799`v, `EN`)
- `[O-7NqDM4c7s]` — Color your Visio BPMN diagram with Excel (`Color by value`, HEX, `40%`)
- `[okbtF9Wzqeg]` — رسم المخططات بإستخدام برنامج مايكروسوفت visio (`90,639`v, `AR`)
- `[qFdnLTPrY-U]` — 1. ما هو برنامج مايكروسوفت Visio (`51,366`v, `AR`)
- `[WtvsjuazpNM]` — تعلم برنامج Microsoft Visio للمبتدئين (`15,404`v, `AR`)
