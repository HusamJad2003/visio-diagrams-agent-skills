# drawio-google-drawings-and-mermaid — Code-First Diagrams & XML Playbook (`v2.0.0` Production)

Engineering guide for living architecture diagrams in Git (**Mermaid**), editable open-standard diagrams (**`draw.io` / diagrams.net**), **Confluence/Jira**, and **Google Drawings / Slides** embedding.

---

## 1. Mermaid Diagram Type Selector & Strict Syntax Guards

Starter pack: [`../../../templates/enterprise_mermaid_pack.md`](../../../templates/enterprise_mermaid_pack.md)

| Diagram Type | Fence Tag | Best Use | Critical Pitfall |
| :--- | :--- | :--- | :--- |
| **Flowchart / Swimlane** | `flowchart LR` / `TD` / `RL` | Approvals, CI/CD, RTL Arabic processes | Unquoted `()`, `[]`, `{}`, `:` inside labels breaks parser |
| **Sequence Diagram** | `sequenceDiagram` | API calls, OAuth, webhook retries | Missing `participant` aliases or mismatched `alt`/`end` blocks |
| **ER Diagram** | `erDiagram` | Database schema & table keys | Spaces in entity/column names (use `snake_case`!) |
| **State Machine** | `stateDiagram-v2` | Order/ticket/approval lifecycles | Missing `[*]` start/end or conflicting transition labels |
| **Architecture / Subgraphs** | `flowchart TB` w/ `subgraph` | Cloud VPC, microservices, data pipelines | Keep `<= 25-30` nodes per view |

### Always-Safe Mermaid Rules (`[BAE7ByhETDw]`, `[hrsyaYWQofg]`, `[qGsQolMh9zE]`)
1. Wrap special labels in double quotes: `A["Validate VAT (15%)"]`.
2. Label every decision edge: `D -->|"Yes"| E` and `D -->|"No"| F`.
3. Use restrained accessible `classDef` colors (`#185C37`, `#0F172A`, `#F8FAFC`, `#DC2626`).
4. Never use reserved word `end` as a node ID (`end_node` instead).
5. **Arabic RTL:** Use `flowchart RL` so flow mirrors Arabic reading direction.

---

## 2. `draw.io` (diagrams.net) XML, Editable `.drawio.svg` & Mermaid Import

Starter XML: [`../../../templates/drawio_minimal_starter.drawio`](../../../templates/drawio_minimal_starter.drawio)

- **Save as `diagram.drawio.svg`:** Embeds editable `.drawio` XML inside crisp vector SVG.
- **Insert Editable Mermaid:** In `app.diagrams.net`, use `+` or `Arrange > Insert > Mermaid` -> select **`Diagram` mode** (NOT `Image`!) -> edit later via **`Edit Mermaid Source`** (`[FXW4_iV5dtc]`, `[tTBYro05U84]`, `[WKjUu1pTyWs]`, `[sDjr0MQWess]`).
- **XML CI Validation:**
  ```python
  import xml.etree.ElementTree as ET
  ET.parse("diagram.drawio")  # catches unescaped '&', '<', '>'
  ```
- **Raw AI XML Rule:** Strip prose/fences so imports start cleanly at `<mxGraphModel>` (`[WPjGaspCBL8]`).

---

## 3. Microsoft ↔ Google Workspace ↔ Atlassian Matrix

| Target App | Best Embed Format | Editable? | Notes |
| :--- | :--- | :---: | :--- |
| **GitHub / Notion / MkDocs** | Inline **Mermaid** fence | Yes (text!) | Zero binary bloat, instant PR diffs |
| **Confluence / Jira** | **`draw.io diagrams` app** | Yes | Embedded inline inside issues/pages (`[5lg62daOGWc]`, `[lPeIXpd0yHs]`) |
| **PowerPoint / Word** | High-res **SVG** (`.drawio.svg`) | Yes | Crisp infinite scaling |
| **Google Docs / Slides** | **draw.io Drive Add-On** or `300%` PNG | Yes (Add-On) | Google Drawings lacks swimlanes |
| **Visio Migration** | Import `.vsdx` → save `.drawio` | Mostly | Re-check connector glue & Arabic glyph widths |

---

## 4. Google Drawings Boundary & Arabic RTL Checklist
- **Use Google Drawings for:** simple 4–8 box callouts inside Docs, annotated screenshots.
- **Avoid for:** BPMN swimlanes, ERDs, `> 15` shapes, or Git architecture docs.
- **RTL Checklist:** `flowchart RL` / Start right; `align=right;whiteSpace=wrap;html=1;` & `dir="rtl"` in draw.io (`[8sc1ONYBmUU]`); Arabic-capable font (`Segoe UI`/`Cairo`/`Noto Sans Arabic`); verify joined glyphs in final PDF/SVG.

---

## 5. Troubleshooting Table

| Defect | Cause | Fix |
| :--- | :--- | :--- |
| `Parse error` in Mermaid | Unquoted special chars or reserved ID `end` | Quote `"..."`, rename ID `end_node` |
| Mermaid inserted as flat image | Chose `Image` mode in draw.io | Re-insert via `Arrange > Insert > Mermaid` -> **`Diagram`** (`[WKjUu1pTyWs]`) |
| `Invalid diagram data` on XML | Extra prose or Markdown fences wrapped around XML | Paste pure `<mxGraphModel>...</mxGraphModel>` (`[WPjGaspCBL8]`) |
| Blurry diagram in Slides | Low-DPI screenshot | Export SVG or `300%` PNG |
| Arabic text overflows box | Server SVG metric assumes Latin width | Add padding or render via Chromium `mmdc` |

---

## 6. Top Verified YouTube Videos
- `[6Juh83sxKkQ]` — BPMN diagram tutorial (*Lucid Software*, `88,682`v, `EN`)
- `[gDkTSoLI-NY]` — Microsoft Visio - Tutorial for Beginners in 13 MINUTES! (`503,353`v, `EN`)
- `[BAE7ByhETDw]`, `[hrsyaYWQofg]` — Diagrams as Code with Mermaid & VS Code
- `[5lg62daOGWc]`, `[lPeIXpd0yHs]` — `draw.io` diagrams in Confluence & Jira
- `[qFdnLTPrY-U]` — 1. ما هو برنامج مايكروسوفت Visio (`51,366`v, `AR`)
- `[uGuOFu8U4ec]` — Microsoft Visio for Beginners (`1,364`v, `AR`)
