# visio-data-visualizer-and-data-graphics — Reference Guide (`v2.0.0` Production)

Deep recipes for **Excel -> Visio Data Visualizer** bidirectional sync, **Data Checker** error recovery, **Org Chart Wizard** with `Emp_ID` photo mapping, **Shape Data** typing, and **Advanced Data Graphics (`Color by value` + Data Bars)**.

---

## 1. Excel -> Visio Data Visualizer (Two-Way Process Sync)

### Setup & Menu Path
1. In Excel: `Insert > Get Add-ins >` search **Visio** -> install **Microsoft Visio Data Visualizer** (`[BDk_FUuHPzA]`, `[Q6_vop2kHCg]`).
2. Select diagram layout (e.g., `Basic Flowchart > Vertical` or `Cross-Functional Flowchart`).
3. Edit the linked Excel table (`tblProcess`) next to the canvas, then click **Refresh** (`[BDk_FUuHPzA]`).
4. Starter CSV schema: [`../../../templates/visio_data_visualizer_schema.csv`](../../../templates/visio_data_visualizer_schema.csv).

### Mandatory Table Columns (`tblProcess`)
| Column | Required | Rules & Gotchas |
| :--- | :---: | :--- |
| `Process Step ID` | Yes | Unique key (`P010`, `P020`, ...). Store as **Text (`@`)** — zero duplicates! |
| `Process Step Description` | Yes | Short verb + noun (`Review Budget`); keep concise for printable boxes |
| `Next Step ID` | Yes* | Blank ONLY on final End node; comma-separated for branches (`P030,P040`) |
| `Connector Label` | Conditional | Exact **1:1 comma count/order** matching `Next Step ID` (`Yes,No`) |
| `Shape Type` | Yes | `Start`, `Process`, `Decision`, `Subprocess`, `End`, `Document`, `Data` |
| `Function` | Swimlane | Department/role lane name (`Requester`, `Finance`, `Procurement`) |
| `Phase` | Swimlane | Stage column (`Intake`, `Review`, `Approval`, `Execute`, `Close`) |

*Import Wizard Note:* The Visio custom data-linking import wizard runs in **5 core steps** (`[jT_R17Oqggs]`).

### Data Checker Error-Repair Workflow (`[F7HwLzQFqEY]`)
1. On **Refresh** error, read the error banner/report.
2. Open **Data Checker** to jump to the exact offending row number.
3. Inspect for: blank `Process Step ID`, duplicate IDs, missing referenced `Next Step ID`, deleted required columns, or mismatched `Next Step ID` / `Connector Label` comma counts.
4. Fix the Excel row, confirm no stray trailing spaces, then click **Retry / Refresh**.

---

## 2. Organization Chart Wizard + `Emp_ID` Photo Mapping (`[6wt4FGjp82c]`, `[vsZoHUlWRKU]`, `[th5b1gVJw5o]`)

1. **Prepare Excel Source:**
   - Required columns: `Emp_ID` (Text `@`), `Full Name`, `Manager_ID` (Text `@`, **blank ONLY for CEO/root**), `Job Title`.
   - Optional columns: `Department`, `Location`, `Email`, `Photo_File` (matched via `Emp_ID`).
   - Validate **zero circular reporting loops** (`A -> B -> A` fails wizard!) and confirm every non-blank `Manager_ID` exists in `Emp_ID`.
2. **CRITICAL:** **Close Excel completely** before clicking `Finish` — an open file lock causes Visio Org Chart import failure (`[_58unU7iLWw]`).
3. **Run Wizard:** `File > New > Organization Chart Wizard` -> choose information already stored in a file -> select Microsoft Excel -> map `Name` and `Reports to` (`Manager_ID`) -> pick the employee **photo folder** mapped by `Emp_ID` -> click **Finish**.
4. **Layout:** For `> 25` employees, export at `A3 Landscape` or split by division pages.

---

## 3. Shape Data Definitions (`[JHKd6huPH8E]`, `[7V2YO5aKKFA]`)

Right-click any shape -> **`Define Shape Data...`** to attach structured metadata (owner, cost, currency, status, SLA hours).

| Field Type (`Type`) | Use For | Pitfall |
| :--- | :--- | :--- |
| `String` | IDs, owner names, text statuses | Default safe option if mixed alphanumeric codes exist |
| `Number` | Counts, SLA minutes, numeric scores | Rejects letters/text — change `Type` to `String` if error occurs (`[JHKd6huPH8E]`) |
| `Currency` | Costs, budgets, contract value | Store pure numeric value; apply currency symbol via format |
| `Fixed List` | Controlled statuses (`Draft;Review;Approved`) | Prevents typos feeding `Color by value` rules |
| `Date` | Effective date, review deadline | Use ISO `YYYY-MM-DD` in linked Excel columns |

---

## 4. Dynamic BPMN Coloring (`Color by value`) & Data Bars (`[O-7NqDM4c7s]`, `[Dg1yz2UK-pc]`)

### Dynamic BPMN `Color by value` Recipe (`[O-7NqDM4c7s]`)
1. Link the Excel sheet to the Visio diagram (`Data` tab) so columns appear in **Data Graphic Fields** (e.g., `Color` or `Status`).
2. Navigate to **`Data > Advanced Data Graphics > Create Data Graphic...`**.
3. Pick the target **`Data field`** -> set **`Displayed as > Color by value`**.
4. Map values to exact **HEX colors** (verified examples from source: Green **`#50C878`**, Cyan/Light Blue **`#27E4FF`**, Purple **`#B6A0DC`**, Amber/Orange **`#F07F00`**) and set **Transparency = `40%`** so text labels stay readable.
5. Click `OK`, press **`Ctrl + A`** to select all shapes, and apply the graphic from the **Data Graphics** gallery.
6. After editing Excel, refresh via **`Data Design > Refresh & Update`**.

### Numeric Data Bars & Indicator Styles (`[Dg1yz2UK-pc]`)
- `Select Shape` -> `Data > Advanced Data Graphics > Edit Data Graphics > Edit Item` -> `Display > Data bar` -> set explicit **`Minimum value`** and **`Maximum value`** (e.g., `1` to `600`).
- Available `Style` options: `Icon set`, `Data bar`, `Color by value`, `Text`, `Speedometer`, `Progress bar`, `Circular`.

---

## 5. Troubleshooting Table

| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| Data Visualizer Refresh Error | Duplicate/blank IDs, deleted required column, or mismatched branch commas | Open **Data Checker**, note row #, fix Excel table, click **Retry** (`[F7HwLzQFqEY]`) |
| Org Chart Wizard fails on `Finish` | Excel workbook still open & locked | Close Excel completely, then re-run **Finish** (`[_58unU7iLWw]`) |
| Shape Data rejects alphanumeric text | Field `Type` set to `Number` instead of `String` | Right-click shape -> `Define Shape Data` -> set `Type` = `String` (`[JHKd6huPH8E]`) |
| `Color by value` looks too dark | `0%` transparency obscures black labels | Set fill transparency to **`40%`** (`[O-7NqDM4c7s]`) |
| Visio Online cannot link live Excel | Visio Plan 1 Web lacks full Desktop Data Linking authoring | Author in Visio Plan 2 Desktop or use Excel Data Visualizer Add-in |

---

## 6. Verified Video Sources
- `[BDk_FUuHPzA]` — Creating a Process Diagram in Visio from Excel 2023 (*MyExcelOnline.com*)
- `[Q6_vop2kHCg]` — Visio Data Visualizer: automatically create process diagrams from Excel data
- `[F7HwLzQFqEY]` — Data Checker & troubleshooting Data Visualizer refresh errors
- `[jT_R17Oqggs]` — 5-step Custom Import wizard in Visio
- `[6wt4FGjp82c]`, `[vsZoHUlWRKU]`, `[th5b1gVJw5o]` — Organization Chart Wizard & `Emp_ID` photo mapping
- `[O-7NqDM4c7s]` — Color your Visio BPMN diagram with Excel (`Color by value`, HEX, `40%` transparency)
- `[Dg1yz2UK-pc]` — Visualize data with Data Bars & indicator styles in Visio
- `[JHKd6huPH8E]`, `[7V2YO5aKKFA]` — Define Shape Data fields & data-linked shapes
