# visio-bpmn-org-charts-and-erd — BPMN, Org Chart, ERD & Visio `<50 MB` Guide (`v1.1.0` Experimental)

Production modeling standards for printable SOPs, compliance flowcharts, HR organization hierarchies, and relational database ERDs across **Microsoft Visio** and **diagrams.net (`draw.io`)**.

---

## 1. Cross-Functional BPMN 2.0 Swimlane Standards

| Element | Shape | Mandatory Rule |
| :--- | :--- | :--- |
| **Start Event** | Thin single circle | Exactly 1 entry trigger per process (e.g., *PO Submitted*); never 2 incoming arrows |
| **Task / Activity** | Rounded rectangle | **Verb + Noun** label (*Verify Invoice*, *Approve Credit Limit*), strictly inside **1 owner lane** |
| **Exclusive Gateway (XOR)** | Diamond (`X` optional) | **>= 2 labeled outgoing paths** (`Yes` / `No`, `>= $10k` / `< $10k`); zero unlabeled branches! |
| **Parallel Gateway (AND)** | Diamond (`+`) | Pair every split with a matching join when both tracks must complete |
| **Sub-Process** | Rounded rect w/ `[+]` | Collapse steps > 6 nodes onto a linked child page (keeps main page printable on A4/A3!) |
| **End Event** | Thick border circle | Clear outcome state (*Paid*, *Rejected & Notified*, *Archived*) |
| **Message Flow** | Dashed arrow w/ open circle | ONLY between **separate Pools** (e.g., Customer ↔ Company), never inside one pool |

### Pre-Release BPMN QA Checklist
- [ ] Every path starting at **Start** reaches a valid **End** (zero dead-ends / infinite loops!).
- [ ] Swimlane boundaries represent **roles/systems**, not people's personal names (*AP Clerk*, not *Ali*).
- [ ] Exception paths (rework, rejection, timeout escalation) drawn distinctly below/opposite the happy path.
- [ ] Legend box documents symbols, version, owner, effective date, and review cycle.

---

## 2. Excel → Visio Data Visualizer (Two-Way Process & Org Chart Sync)

### Process Flowchart Table Schema (CSV/XLSX `tblProcess`)
| Process Step ID | Process Step Description | Next Step ID | Connector Label | Shape Type | Function (Swimlane) | Phase |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `P010` | Receive Purchase Request | `P020` | | Start | Requester | Intake |
| `P020` | Validate Budget Available | `P030,P040` | `Yes,No` | Decision | Finance | Review |
| `P030` | Issue Purchase Order | `P050` | | Process | Procurement | Execute |
| `P040` | Return with Deficit Note | `P060` | | Process | Requester | Intake |

*Trap:* Multiple branches in `Next Step ID` **must** match the exact count/order of comma-separated `Connector Label` values (`P030,P040` ↔ `Yes,No`)!

### Org Chart Wizard Table Schema (`tblOrgChart`)
`EmployeeID | Name | Title | Department | ReportsToID | Location | Email | PhotoPath`
- **Rules:** Root CEO row leaves `ReportsToID` **blank**; store `EmployeeID`/`ReportsToID` as **Text (`@`)**; verify zero circular reporting loops (`A → B → A` crashes Org Chart Wizard!); export crisp PDF at `A3 Landscape` if > 25 nodes.

---

## 3. Crow's Foot ERD Conventions (Links to `access-agent-skills` & SQL)

| Notation | Meaning | Example |
| :--- | :--- | :--- |
| `||--o{` | One-to-Zero-or-Many (`1:N`) | `CUSTOMER` places `0..*` `ORDER`s |
| `||--|{` | One-to-One-or-Many | `ORDER` has `1..*` `ORDER_LINE`s |
| `||--||` | Mandatory One-to-One (`1:1`) | `EMPLOYEE` has `1` `PAYROLL_PROFILE` |
| `}o--o{` | Conceptual Many-to-Many (`M:N`) | **Resolve via Junction Table** before physical SQL/Access build! |

- Always mark **`PK`**, **`FK`**, and **`UK`** (unique key) explicitly; group entities by domain color (Master = Slate, Transaction = Green `#185C37`, Lookup = Amber).
- Verify exact field names & data types (`VARCHAR`, `INT`, `DECIMAL(12,2)`, `DATE`) before handing off to developers or Microsoft Access!

---

## 4. Visio `<50 MB` Online Splitting & Print Layout Rules

1. **File-Size Audit:** Rename `.vsdx` → `.zip`, inspect `visio/media/` for bloated PNG/BMP attachments. Resize embedded photos to `150 DPI` WebP/JPEG before pasting.
2. **Modular Splitting:** Cap single `.vsdx` files at **`<= 12–15` pages** and **`< 50 MB`** (target `< 15 MB` for snappy SharePoint/Teams rendering!). Link parent overview boxes to child `.vsdx` SharePoint URLs.
3. **Arabic RTL Swimlane Layout:** Place Start Event on the **right**, draw happy-path arrows right-to-left (`←`), align labels `Right`, widen rounded rectangles by **+20%** so Arabic glyphs never clip on PDF print.
4. **Print / PDF Setup:** Use `A4 Landscape` (`<= 12` shapes) or `A3 Landscape` (`13–30` shapes); turn **Grid OFF**, set `0.5 cm` margins, enable **Fit to 1 sheet wide × 1 tall**, and verify vector text remains selectable in PDF.

---

## 5. Troubleshooting Table

| Error / Issue | Cause | Resolution |
| :--- | :--- | :--- |
| Data Visualizer rejects Excel row | Duplicate `Process Step ID` or mismatched `Next Step ID` / `Connector Label` count | Deduplicate IDs (`P010, P020...`) and ensure every branch comma aligns 1:1 |
| Org Chart Wizard fails / loops | Circular `ReportsToID` or orphan manager ID | Confirm every non-blank `ReportsToID` exists in `EmployeeID` & single root exists |
| Visio Web hangs loading diagram | `> 50 MB` file or complex CAD `.dwg` layers embedded | Convert `.dwg` layer to flat background PNG at 150 DPI or split into sub-files |
| Connectors cross through text labels | Default straight routing | Switch to **Right-Angle Connector** + **Layout → Re-Layout Page** |
| `.vsdx` inaccessible to Mac/Linux reviewers | No local Visio desktop license | Open `.vsdx` in **draw.io** or export multi-page bookmarked PDF + SVG pack |

---

## 6. Top Verified YouTube Videos (`119`-video catalog)
- [Microsoft Visio - Tutorial for Beginners in 13 MINUTES! [FULL GUIDE]](https://www.youtube.com/watch?v=gDkTSoLI-NY) — *Skills Factory* (`503,353`v, `EN`)
- [Microsoft Visio - Tutorial for Beginners in 14 MINS!](https://www.youtube.com/watch?v=YfxCs1HG8QE) — *Skills Factory* (`51,202`v, `EN`)
- [The Only BPMN Tutorial You Will Ever Need To Watch](https://www.youtube.com/watch?v=Eutdbh03W5k) — *Stefano - The Agile Business Analyst* (`316,556`v, `EN`)
- [Creating a Process Diagram in Visio from Excel 2023](https://www.youtube.com/watch?v=BDk_FUuHPzA) — *MyExcelOnline.com* (`47,799`v, `EN`)
- [رسم المخططات بإستخدام برنامج مايكروسوفت visio](https://www.youtube.com/watch?v=okbtF9Wzqeg) — *عبد المطلب العبور* (`90,639`v, `AR`)
- [تعلم برنامج Microsoft Visio للمبتدئين](https://www.youtube.com/watch?v=WtvsjuazpNM) — *Electrical Engineers Planet* (`15,404`v, `AR`)
