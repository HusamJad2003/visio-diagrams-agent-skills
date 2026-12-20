# drawio-google-drawings-and-mermaid — Code-First Diagrams & XML Playbook (`v1.1.0` Experimental)

Engineering guide for living architecture diagrams in Git (**Mermaid**), editable open-standard diagrams (**`draw.io` / diagrams.net**), and **Google Drawings / Slides** embedding.

---

## 1. Mermaid Diagram Type Selector & Strict Syntax Guards

Use ready-to-copy validated examples in [`../../templates/enterprise_mermaid_pack.md`](../../../templates/enterprise_mermaid_pack.md)!

| Diagram Type | Fence Tag | Best Use | Critical Pitfall |
| :--- | :--- | :--- | :--- |
| **Flowchart / Swimlane** | `flowchart LR` / `TD` / `RL` | Approvals, CI/CD, RTL Arabic processes | Unquoted `()`, `[]`, `{}`, `:` inside labels breaks parser |
| **Sequence Diagram** | `sequenceDiagram` | API calls, OAuth, webhook retries | Missing `participant` aliases or mismatched `alt`/`end` blocks |
| **ER Diagram** | `erDiagram` | Database schema & table keys | Spaces in entity/column names (use `snake_case`!) |
| **State Machine** | `stateDiagram-v2` | Order/ticket/approval lifecycles | Missing `[*]` start/end or conflicting transition labels |
| **Architecture / Subgraphs** | `flowchart TB` w/ `subgraph` | Cloud VPC, microservices, data pipelines | Avoid unsupported experimental keywords across older viewers |

### Always-Safe Mermaid Formatting Rules
1. Wrap special labels in double quotes: `A["Validate VAT (15%)"]` instead of `A[Validate VAT (15%)]`.
2. Label every decision edge explicitly: `D -->|"Yes"| E` and `D -->|"No"| F`.
3. Add accessible, restrained palette `classDef` styling (`#185C37` Green, `#0F172A` Navy, `#F8FAFC` Slate, `#DC2626` Error) — avoid blinding neon gradients!
4. Keep **1 file = 1 concern** (`<= 25–30` nodes); link overview → detail diagram when systems grow larger.
5. **Arabic RTL tip:** Use `flowchart RL` so start→finish mirrors natural Arabic reading order; keep code tokens/endpoints on a separate line or inside quotes.

---

## 2. `draw.io` (diagrams.net) XML & Git Workflow

Start from [`../../templates/drawio_minimal_starter.drawio`](../../../templates/drawio_minimal_starter.drawio) (XML verified!).

### Best Practice: Editable `.drawio.svg` / `.drawio.png`
- Save diagrams as **`diagram.drawio.svg`** (embeds the full `.drawio` XML inside a crisp vector SVG!).
- **Result:** GitHub/Markdown/Docs/Slides render crisp SVG immediately, **AND** reopening `diagram.drawio.svg` in `draw.io` recovers every editable box & arrow!
- **Validation command (run in CI):**
  ```python
  import xml.etree.ElementTree as ET
  ET.parse("diagram.drawio")  # raises ParseError on broken XML/unescaped '&'
  ```

### Microsoft ↔ Google Workspace Integration Matrix
| Target App | Best Embed Format | Keeps Editable? | Notes |
| :--- | :--- | :---: | :--- |
| **GitHub / Notion / MkDocs** | Inline **Mermaid** fence | Yes (text!) | Zero binary bloat, instant PR diffs |
| **PowerPoint / Word** | High-res **SVG** (or 300 DPI PNG) | Via `.drawio.svg` | PowerPoint supports native SVG crisp scaling |
| **Google Docs / Slides** | **draw.io Drive Add-On** or PNG | Yes (Add-On) | Google Drawings lacks swimlanes/auto-layout |
| **Visio Migration** | Import `.vsdx` → save `.drawio` | Mostly | Re-check connector glue & Arabic font widths after import |

---

## 3. Google Drawings — When to Use (and When NOT To)

- **Use Google Drawings** for: simple 4–8 box callouts inside Google Docs, annotated screenshots, lightweight org boxes synced directly inside Drive.
- **Avoid Google Drawings** for: BPMN swimlanes, ERDs, >15 shapes, multi-page process books, or Git-versioned software architecture — use **draw.io** or **Mermaid** instead!

---

## 4. Arabic RTL Checklist for Mermaid, draw.io & Slides
- [ ] Process direction right-to-left (`flowchart RL` / Start right, End left).
- [ ] `draw.io` shape style includes `align=right;whiteSpace=wrap;html=1;` and Arabic-capable font (`Segoe UI`/`Cairo`/`Noto Sans Arabic`).
- [ ] Mixed Arabic + Latin IDs (`SKU-101`, `HTTPS`, `JWT`) separated cleanly by line breaks or parentheses.
- [ ] Exported SVG/PDF inspected visually (zero disconnected glyphs, zero clipped right/left edges).

---

## 5. Troubleshooting Table

| Defect | Cause | Fix |
| :--- | :--- | :--- |
| `Parse error` in Mermaid viewer | Unescaped quotes, brackets, or reserved word (`end`) as node ID | Rename ID (`end_node`), quote text label `"..."`, remove stray HTML |
| `.drawio` XML fails to open | Unescaped `&`, `<`, `>` inside `value=""` attributes | Escape `&amp;`, `&lt;`, `&gt;` & validate via `xml.etree.ElementTree.parse` |
| Blurry diagram pasted into Slides | Low-DPI screenshot instead of vector/high-DPI export | Export `draw.io` at **300% PNG** or **SVG** (via Drive add-on) |
| Mermaid Arabic text overflows box | Server SVG metric estimates Latin glyph width | Add trailing padding spaces, shorten label line length, or render via Chromium `mmdc` |
| Unrequested auto-layout scrambles manual grid | Clicking Arrange → Layout on curated swimlanes | Keep manual coordinates locked inside `draw.io` containers/groups |

---

## 6. Top Verified YouTube Videos (`119`-video catalog)
- [BPMN diagram tutorial](https://www.youtube.com/watch?v=6Juh83sxKkQ) — *Lucid Software* (`88,682`v, `EN`)
- [Microsoft Visio - Tutorial for Beginners in 13 MINUTES! [FULL GUIDE]](https://www.youtube.com/watch?v=gDkTSoLI-NY) — *Skills Factory* (`503,353`v, `EN`)
- [Creating a Flowchart in Microsoft Visio](https://www.youtube.com/watch?v=g_ssf0vvvgg) — *MyExcelOnline.com* (`32,125`v, `EN`)
- [The Only BPMN Tutorial You Will Ever Need To Watch](https://www.youtube.com/watch?v=Eutdbh03W5k) — *Stefano - The Agile Business Analyst* (`316,556`v, `EN`)
- [1. ما هو برنامج مايكروسوف What's Microsoft Visio](https://www.youtube.com/watch?v=qFdnLTPrY-U) — *تكنو U* (`51,366`v, `AR`)
- [💥 Microsoft Visio for Beginners](https://www.youtube.com/watch?v=uGuOFu8U4ec) — *SkillsBuild Security* (`1,364`v, `AR`)
