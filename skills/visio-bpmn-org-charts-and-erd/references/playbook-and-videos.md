# visio-bpmn-org-charts-and-erd — BPMN, Org Chart, ERD & Visio `<50 MB` Guide (`v2.0.0` Production)

Production modeling standards for printable SOPs, compliance flowcharts, HR organization hierarchies, and relational database ERDs across **Microsoft Visio** and **diagrams.net (`draw.io`)**.

---

## 1. Cross-Functional BPMN 2.0 Swimlane Standards

| Element | Shape | Mandatory Rule |
| :--- | :--- | :--- |
| **Start Event** | Thin single circle | Exactly 1 entry trigger per process (e.g., *PO Submitted*); never 2 incoming arrows |
| **Task / Activity** | Rounded rectangle | **Verb + Noun** label (*Verify Invoice*, *Approve Credit Limit*), strictly inside **1 owner lane** |
| **Exclusive Gateway (XOR)** | Diamond (`X` optional) | **>= 2 labeled outgoing paths** (`Yes` / `No`, `>= $10k` / `< $10k`); zero unlabeled branches |
| **Parallel Gateway (AND)** | Diamond (`+`) | Pair every split with a matching join when both tracks must complete |
| **Sub-Process** | Rounded rect w/ `[+]` | Collapse steps > 6 nodes onto a linked child page (keeps main page printable on A4/A3) |
| **End Event** | Thick border circle | Clear outcome state (*Paid*, *Rejected & Notified*, *Archived*) |
| **Message Flow** | Dashed arrow w/ open circle | ONLY between **separate Pools** (e.g., Customer ↔ Company), never inside one pool |

### Connector Glue & Alignment Hygiene (`[_58unU7iLWw]`, `[7rIkVdL82vQ]`, `[EuWLS-s5zbY]`, `[56upl-GYflU]`)
- **Glue to Shape Body, NOT Edge Ports:** Dragging connectors onto the **body of the shape** lets Visio auto-select the cleanest port and keeps arrows straight when shapes move (`[_58unU7iLWw]`).
- **AutoConnect:** Hover over shapes to use Visio blue quick-connect arrows (`[7gXeA28u46E]`, `[7rIkVdL82vQ]`).
- **Alignment & Spacing:** Select group -> `Home > Arrange > Align` (`Align Top` / `Align Bottom`) and `Position > Distribute Horizontally / Vertically` (`[EuWLS-s5zbY]`, `[56upl-GYflU]`).
- **Line Styling:** `Home > Shape Styles > Line` controls `Weight`, `Dashes`, and `Arrows`; use `Gradient fill` carefully to highlight critical paths (`[_58unU7iLWw]`, `[yVOmB4qsL4c]`).

---

## 2. Excel → Visio Data Visualizer & Org Chart Summary

*(For full Data Checker recovery, Shape Data types, `Color by value` HEX coloring & `40%` transparency, see `visio-data-visualizer-and-data-graphics`!)*

### Process Flowchart Table Schema (`tblProcess`)
Starter CSV: [`../../../templates/visio_data_visualizer_schema.csv`](../../../templates/visio_data_visualizer_schema.csv)

| Process Step ID | Process Step Description | Next Step ID | Connector Label | Shape Type | Function (Swimlane) | Phase |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `P010` | Submit Purchase Request | `P020` | | Start | Requester | Intake |
| `P030` | Budget Available? | `"P040,P050"` | `"Yes,No"` | Decision | Finance | Review |
| `P040` | Approve Purchase Order | `P060` | | Process | Finance | Approval |
| `P050` | Return with Deficit Note | `P070` | | Process | Requester | Intake |

*Trap:* Multiple branches in `Next Step ID` **must** be quoted in CSV and match the exact count/order of comma-separated `Connector Label` values.

### Org Chart Wizard Table Schema (`tblOrgChart`) (`[6wt4FGjp82c]`, `[vsZoHUlWRKU]`, `[th5b1gVJw5o]`)
`Emp_ID | Full Name | Job Title | Department | Manager_ID | Location | Email | Photo_File`
- CEO/root leaves `Manager_ID` **blank**; store IDs as **Text (`@`)**; zero circular reporting loops; **close Excel before clicking `Finish`** (`[_58unU7iLWw]`).

---

## 3. Crow's Foot ERD Conventions (`[EuWLS-s5zbY]`, `[hktyW5Lp0Vo]`)

| Notation | Meaning | Example |
| :--- | :--- | :--- |
| `||--o{` | One-to-Zero-or-Many (`1:N`) | `CUSTOMER` places `0..*` `ORDER`s |
| `||--|{` | One-to-One-or-Many | `ORDER` has `1..*` `ORDER_LINE`s |
| `||--||` | Mandatory One-to-One (`1:1`) | `EMPLOYEE` has `1` `PAYROLL_PROFILE` |
| `}o--o{` | Conceptual Many-to-Many (`M:N`) | **Resolve via Junction Table** before physical SQL/Access build! |

- Always mark **`PK`**, **`FK`**, and **`UK`** explicitly; group entities by domain color (Master = Slate, Transaction = Green `#185C37`, Lookup = Amber).

---

## 4. Visio `<50 MB` Online Splitting, Cross-Office Sync & Print Rules
1. **File-Size Audit:** Rename `.vsdx` → `.zip`, inspect `visio/media/`, resize rasters to `150 DPI`.
2. **Modular Splitting:** Cap single `.vsdx` files at **`<= 12–15` pages** and **`< 50 MB`** (target `< 15 MB` for Teams/SharePoint).
3. **Cross-Office Embed:** Copy/paste into Word/PowerPoint for double-click editing, or export workflows for SharePoint Designer (`[WtvsjuazpNM]`, `[wZFO5rJYWPs]`).
4. **Arabic RTL:** `View > View Direction > Right-to-Left` (`[56upl-GYflU]`), Start on RIGHT, flow left, widen shapes `+20%`.
5. **Print / PDF:** `A4 Landscape` (`<= 12` shapes) or `A3 Landscape` (`13–30` shapes); `Design > Size > Fit to Drawing` -> `File > Export > PDF` (`[YfxCs1HG8QE]`, `[uOLIW-5Ka_U]`, `[xqdjUlagkFw]`).

---

## 5. Troubleshooting Table

| Error / Issue | Cause | Resolution |
| :--- | :--- | :--- |
| Data Visualizer rejects row | Duplicate ID or mismatched branch commas | Open **Data Checker** (`[F7HwLzQFqEY]`), deduplicate IDs, align comma counts |
| Org Chart Wizard fails | Excel still open or circular `Manager_ID` | Close Excel (`[_58unU7iLWw]`), confirm single root & zero loops |
| Arrows break when moving boxes | Glued to edge port instead of shape body | Re-drag connector onto the **body** of the shape (`[_58unU7iLWw]`) |
| Visio Web hangs loading | `> 50 MB` file or raw CAD `.dwg` layers | Flatten `.dwg` to 150 DPI PNG or split into linked sub-files |
| No Visio license on Mac/Linux | Desktop Visio is Windows-only | Open `.vsdx` in **draw.io** or ship vector PDF + SVG pack |

---

## 6. Top Verified YouTube Videos
- `[gDkTSoLI-NY]` — Microsoft Visio - Tutorial for Beginners in 13 MINUTES! (*Skills Factory*, `503,353`v, `EN`)
- `[YfxCs1HG8QE]` — Microsoft Visio - Tutorial for Beginners in 14 MINS! (`51,202`v, `EN`)
- `[Eutdbh03W5k]` — The Only BPMN Tutorial You Will Ever Need To Watch (`316,556`v, `EN`)
- `[BDk_FUuHPzA]` — Creating a Process Diagram in Visio from Excel 2023 (`47,799`v, `EN`)
- `[81fGpNBhHPk]`, `[-WCDzjHp1C0]` — Cross-Functional / Swimlane flowcharts in Visio
- `[okbtF9Wzqeg]` — رسم المخططات بإستخدام برنامج مايكروسوفت visio (`90,639`v, `AR`)
- `[WtvsjuazpNM]` — تعلم برنامج Microsoft Visio للمبتدئين (`15,404`v, `AR`)
- `[QJPAW0Fonj8]` — Employment Requisition swimlane project example
