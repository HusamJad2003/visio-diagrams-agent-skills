# ai-text-to-diagram-and-drawio-mermaid-automation — Reference Guide (`v2.0.0` Production)

Playbook for **Draw.io editable Mermaid mode**, **AI Text-to-Diagram prompting**, **MCP servers (`drawio-mcp`, `antigravity-drawio-mcp`)**, **Lucidchart custom-data formulas**, and **Visio `<50 MB` web splitting + Arabic RTL mirroring**.

---

## 1. Draw.io Editable `Insert > Mermaid` Workflow (`[FXW4_iV5dtc]`, `[tTBYro05U84]`, `[WKjUu1pTyWs]`, `[sDjr0MQWess]`)

1. Open `app.diagrams.net` (or Draw.io Desktop).
2. Click **`+`** on the top toolbar -> **`Mermaid`**, or use **`Arrange > Insert > Mermaid`**.
3. Paste valid Mermaid source (e.g., `flowchart LR`, `sequenceDiagram`, `erDiagram`).
4. **CRITICAL MODE CHOICE:** Select **`Diagram`** (NOT `Image`!) before clicking **Insert** (`[WKjUu1pTyWs]`).
   - `Diagram` mode converts nodes/edges into **editable vector shapes**.
   - `Image` mode embeds a flat uneditable picture!
5. To revise later, select the generated diagram and open **`Edit Mermaid Source`** (`[sDjr0MQWess]`, `[WKjUu1pTyWs]`).

### Quick Mermaid Starter
```mermaid
flowchart LR
    A["Start: Submit Request"] --> B{"Manager Review"}
    B -->|"Yes"| C["Process Approval"]
    B -->|"No"| D["Reject Request"]
    C --> E(["End"])
    D --> E(["End"])
```

---

## 2. AI Text-to-Diagram Prompting & XML Sanitation (`[wOuMekbRRkI]`, `[3lX2FzmdnNM]`, `[9ayq4Xw5MFs]`, `[WPjGaspCBL8]`)

- **Scope:** Modern AI diagramming libraries support up to **`44` diagram types** (`[9ayq4Xw5MFs]`).
- **Prompt Contract (Zero Parse Errors):**
  - Ask explicitly for **pure `<mxGraphModel>...</mxGraphModel>` XML** OR **pure Mermaid syntax** with **zero prose preamble** and **zero Markdown fences** when pasting straight into Draw.io.
  - Specify: diagram type, direction (`LR` / `TD` / `RL` for Arabic RTL), exact role swimlanes, labeled decision branches (`Yes`/`No`), and max node count (`<= 25` per view).
- **Fixing `"Invalid diagram data"` on XML Import (`[WPjGaspCBL8]`):**
  - Strip *all* conversational intro text and triple-backtick fences.
  - Ensure input begins cleanly at `<mxGraphModel>` and ends at `</mxGraphModel>`.
  - Escape literal `&` as `&amp;`, `<` as `&lt;`, and `>` as `&gt;` inside `value="..."` attributes.

---

## 3. Draw.io MCP Server Configurations (`[ChbHNOm_JpI]`, `[YZ2QvyrvdjI]`)

### Option A: `drawio-mcp` (`claude_desktop_config.json`) (`[ChbHNOm_JpI]`)
```json
{
  "mcpServers": {
    "drawio": {
      "command": "npx",
      "args": ["-y", "drawio-mcp"]
    }
  }
}
```
*Prerequisite:* Node.js and `npx` must be installed and on `PATH`; otherwise the MCP server fails to launch.

### Option B: `antigravity-drawio-mcp` (Draw.io Desktop Python MCP) (`[YZ2QvyrvdjI]`)
```powershell
pip install antigravity-drawio-mcp
```
*(Or clone `https://github.com/S-SUAN-S/antigravity-drawio-mcp.git` and run `pip install .`.)*

---

## 4. Lucidchart Custom Data & Page Rollup Formulas (`[n7pi9Psa4XU]`)

- **Custom Data vs Data Linking:** Use **Custom Data** for new diagram-only fields; use **Data Linking** when pulling rows from an external spreadsheet (both can coexist!).
- **Numeric Hygiene:** Enter **raw numbers only** inside numeric fields (e.g., `Time (mins)` = `5`, NOT `"5 mins"` — put the unit in the **field title**!).
- **Page Rollup Formula (sum every descendant shape):**
  ```text
  =SUM(DESCENDANTS., 'Time (mins)')
  ```
- **Pull Page Total onto a Summary Shape:**
  ```text
  =PAGE. 'Total Time (mins)'
  ```

---

## 5. Visio `<50 MB` Web Splitting & Arabic RTL Mirroring

| Requirement | Exact Standard |
| :--- | :--- |
| **OneDrive Visio Storage (Plan 1/2)** | `2 GB` baseline cloud storage (`[uGuOFu8U4ec]`) |
| **Visio Online File Cap** | Keep `.vsdx` **`< 50 MB`** (target `< 15 MB` for fast Teams/SharePoint load); split `> 12-15` pages into linked sub-files |
| **Visio Arabic RTL** | `View > View Direction > Right-to-Left` (`[56upl-GYflU]`); widen boxes `+20%`; use `Segoe UI` / `Cairo` / `Tajawal` |
| **Draw.io Arabic RTL** | Set `align=right;whiteSpace=wrap;html=1;` & `dir="rtl"` inside HTML labels (`[8sc1ONYBmUU]`) |
| **Mermaid Arabic RTL** | Use `flowchart RL`; test HarfBuzz glyph shaping in target renderer before shipping PDF/SVG |
| **Print Export** | `Design > Size > Fit to Drawing` -> `File > Export > PDF` to prevent cropped edges (`[YfxCs1HG8QE]`, `[uOLIW-5Ka_U]`, `[xqdjUlagkFw]`) |

---

## 6. Troubleshooting Table

| Error / Defect | Root Cause | Fix |
| :--- | :--- | :--- |
| Mermaid diagram uneditable in Draw.io | Inserted as `Image` instead of `Diagram` | Delete, re-run `Arrange > Insert > Mermaid`, choose **`Diagram`** (`[WKjUu1pTyWs]`) |
| `Invalid diagram data` on Draw.io XML import | Prose or Markdown fences wrapped around `<mxGraphModel>` | Paste pure XML starting at `<mxGraphModel>` (`[WPjGaspCBL8]`) |
| `drawio-mcp` fails to start | Missing Node.js / `npx` on system `PATH` | Install Node.js LTS, confirm `npx --version` works, restart client |
| Lucidchart `=SUM(DESCENDANTS...)` returns error/`0` | Units typed inside numeric field (`"5 mins"`) | Put pure number `5` in value, `(mins)` in field name (`[n7pi9Psa4XU]`) |
| Arabic characters reversed/detached | Missing RTL text direction or non-Arabic font fallback | Enable `View Direction > Right-to-Left` / `dir="rtl"` + `Cairo`/`Segoe UI` (`[8sc1ONYBmUU]`) |

---

## 7. Verified Video Sources
- `[wOuMekbRRkI]`, `[3lX2FzmdnNM]` — AI Text-to-Diagram in Draw.io & Copilot/Gemini
- `[ChbHNOm_JpI]` — Architecture diagrams with MCP (`drawio-mcp`, Excalidraw, Claude Code)
- `[YZ2QvyrvdjI]` — `antigravity-drawio-mcp` free Draw.io AI flowchart automation
- `[FXW4_iV5dtc]`, `[tTBYro05U84]`, `[WKjUu1pTyWs]`, `[sDjr0MQWess]` — Draw.io `Insert > Mermaid`, `Diagram` mode & `Edit Mermaid Source`
- `[WPjGaspCBL8]` — Fixing `Invalid diagram data` XML imports in Draw.io
- `[n7pi9Psa4XU]` — Lucidchart Custom Data & `=SUM(DESCENDANTS.)` formulas
- `[9ayq4Xw5MFs]` — 44 AI diagram types benchmark
- `[56upl-GYflU]`, `[8sc1ONYBmUU]` — Visio/Draw.io Arabic RTL `View Direction` & text direction
