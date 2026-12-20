# visio-diagrams-orchestrator — Dual-Platform Playbook, Limits & Video Library (`v1.1.0` Experimental)

Master routing guide, official Microsoft/Google/draw.io limits, Arabic RTL rules, and verified video references distilled from **`119` YouTube videos (`77` EN / `42` AR)**.

---

## 1. Platform Selection Matrix (Microsoft Visio ↔ Google Drawings ↔ draw.io ↔ Mermaid)

| Criterion | Microsoft Visio (Plan 2 / Web) | Google Drawings | diagrams.net (`draw.io`) | Mermaid (Markdown / Git) |
| :--- | :--- | :--- | :--- | :--- |
| **Best For** | Enterprise BPMN, CAD floorplans, Excel Data Visualizer, SharePoint SOPs | Quick inline Google Docs sketches, simple org boxes | Cross-platform desktop/web BPMN, AWS/Azure/GCP icons, editable XML | Living RFCs, ADRs, sequence, ER, state & architecture docs in Git |
| **Version Control (Diff)** | Binary `.vsdx` (no text diff) | Cloud only (version history) | XML `.drawio` (diffable!) | **Plain-text native PR diffs** |
| **Offline Desktop** | Windows desktop (`Plan 2`) | Browser-focused | **Free desktop app** (Win/Mac/Linux) | VS Code / CLI (`mmdc`) |
| **Excel/Sheets Sync** | Native **Data Visualizer** (Excel → Flowchart) | Manual / Apps Script | CSV import → auto-layout | Scripted generation from CSV/SQL |
| **License Cost** | Paid M365 add-on (`Plan 1`/`2`) | Free w/ Google account | **Free / Open Source** | **Free / Open Source** |
| **Arabic RTL Support** | Good (manual flip of swimlanes) | Good (textbox alignment) | Good (explicit `rtl=1` / align right) | Variable — verify viewer shaping! |
| **Print Export** | Multi-page tiled vector PDF/SVG | PDF / PNG / SVG | Vector PDF / SVG / PNG (transparent) | SVG / PDF / PNG via `mmdc` |

### Fast Routing Rule
- Living engineering documentation / GitHub README / ADRs → **`drawio-google-drawings-and-mermaid`** (Mermaid first!).
- Printable multi-role BPMN, org charts from Excel HR data, physical network/ERD compliance packs → **`visio-bpmn-org-charts-and-erd`**.
- External contractors lacking Visio licenses → **`draw.io` `.drawio` XML** (imports `.vsdx` and exports crisp vector PDF/SVG!).

---

## 2. Official Quotas & Hard Platform Limits

| Platform | Limit / Constraint | Mitigation |
| :--- | :--- | :--- |
| **Visio for the Web (SharePoint/Teams)** | **`50 MB` max `.vsdx` upload/view** (typical practical ceiling) | Split multi-department models into linked sub-process files; compress embedded raster images to 150 DPI |
| **Visio Desktop vs Plan 1 Web** | Plan 1 lacks full CAD import, VBA macros, custom Stencil authoring & Data Linking | Confirm license tier during Discovery Gate before designing Excel-linked refresh diagrams |
| **Google Drawings** | No native swimlane auto-routing, no multi-page tabs, no BPMN validator | Switch to `draw.io` (Google Drive add-on) or Lucidchart for >15-node diagrams |
| **Mermaid (`mermaid-js`)** | Very large graphs (`>100` nodes) become unreadable spaghetti in GitHub preview | Split into Domain Overview + `subgraph` drill-down diagrams (`<= 25–30` nodes per diagram) |
| **Starter Templates** | Ready-to-copy valid diagrams in [`../../templates/`](../../../templates/) | `enterprise_mermaid_pack.md` (5 diagrams) + `drawio_minimal_starter.drawio` |

---

## 3. Arabic RTL & BiDi Diagram Rules

1. **Reading Flow Mirroring:** Mirror process flow **right-to-left** (`flowchart RL` in Mermaid, Start node on the **RIGHT** in Visio/draw.io, End node on the **LEFT**).
2. **Swimlane Header Placement:** Keep cross-functional swimlane role labels on the **right edge** for Arabic horizontal lanes (or top edge for vertical columns ordered right-to-left).
3. **BiDi Mixed Tokens:** Never mix raw Latin acronyms (`API`, `SKU-01`, `ERP`) and Arabic punctuation in narrow boxes — wrap Latin IDs in parentheses or put English technical codes on a clean second line (`<br/>`).
4. **Font Selection:** Use `Segoe UI`, `Cairo`, `Tajawal`, or `Noto Sans Arabic` installed on the exporting machine so Arabic letters remain joined in PDF/SVG exports (avoid Helvetica/DejaVu Sans fallbacks!).
5. **Mermaid RTL Check:** Confirm target renderer (GitHub, Notion, MkDocs, VS Code) renders joined Arabic text cleanly before finalizing; if SVG clips Arabic widths, increase node padding or export via Chromium-backed `draw.io`.

---

## 4. Troubleshooting Common Diagram Defects

| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| Visio Web refuses to open `.vsdx` | File `> 50 MB` or unsupported legacy `.vsd` format | Convert `.vsd → .vsdx`, strip uncompressed screenshots, split pages by department |
| Mermaid syntax error in GitHub | Unquoted `()`, `[]`, `:`, or HTML tags inside node labels | Quote labels: `id["Validate Order (VAT 15%)"]`; avoid `<script>` or raw `<br>` conflicts |
| Arrow spaghetti crossing shapes | Too many cross-lane loops or bidirectional edges | Re-order swimlanes by handoff frequency; split sub-processes using Off-Page Reference nodes |
| Arabic text disconnected in PDF export | Renderer lacks HarfBuzz/RTL font shaping | Switch export engine to Visio Desktop, Chrome/draw.io vector PDF, or embedded Cairo/Segoe UI font |
| Connectors detached when moving boxes | Lines snapped to grid/background instead of shape glue ports | Enable **Snap & Glue** (Visio) / **Connection Points** (`draw.io`) and drag until green/blue anchor glows |

---

## 5. Top Verified YouTube Videos (from `119`-video CSV: `77` EN / `42` AR)
- [Microsoft Visio - Tutorial for Beginners in 13 MINUTES! [FULL GUIDE]](https://www.youtube.com/watch?v=gDkTSoLI-NY) — *Skills Factory* (`503,353`v, `EN`)
- [The Only BPMN Tutorial You Will Ever Need To Watch (For Beginners)](https://www.youtube.com/watch?v=Eutdbh03W5k) — *Stefano - The Agile Business Analyst* (`316,556`v, `EN`)
- [BPMN diagram tutorial](https://www.youtube.com/watch?v=6Juh83sxKkQ) — *Lucid Software* (`88,682`v, `EN`)
- [Creating a Process Diagram in Visio from Excel 2023](https://www.youtube.com/watch?v=BDk_FUuHPzA) — *MyExcelOnline.com* (`47,799`v, `EN`)
- [Creating a Flowchart in Microsoft Visio](https://www.youtube.com/watch?v=g_ssf0vvvgg) — *MyExcelOnline.com* (`32,125`v, `EN`)
- [رسم المخططات بإستخدام برنامج مايكروسوفت visio](https://www.youtube.com/watch?v=okbtF9Wzqeg) — *عبد المطلب العبور* (`90,639`v, `AR`)
- [1. ما هو برنامج مايكروسوف What's Microsoft Visio](https://www.youtube.com/watch?v=qFdnLTPrY-U) — *تكنو U* (`51,366`v, `AR`)
- [تعلم برنامج Microsoft Visio للمبتدئين](https://www.youtube.com/watch?v=WtvsjuazpNM) — *Electrical Engineers Planet* (`15,404`v, `AR`)

**Official & OSS References:** `mermaid-js/mermaid` · `jgraph/drawio` · Microsoft Visio Data Visualizer docs
