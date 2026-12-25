---
name: ai-text-to-diagram-and-drawio-mermaid-automation
description: Editable Draw.io Insert Mermaid mode, AI prompts, drawio-mcp, Brand DNA styling, and Lucidchart rollups.
---

# ai-text-to-diagram-and-drawio-mermaid-automation *(v2.1.0 — Production)*

Automate **brand-matched** diagrams with **AI Text-to-Diagram**, **Draw.io MCP (`drawio-mcp` / `antigravity-drawio-mcp`)**, **editable Mermaid mode**, **Lucidchart rollups**, and **`<50 MB` Visio + RTL hygiene**.

## Core Workflow
1. **Brand DNA Styling First:** Run [`brand_dna_diagram.py`](../../templates/brand_dna_diagram.py) on the client logo (or `--primary-hex`) to inject WCAG-verified Mermaid `%%{init:...}%%`, `draw.io` corner/stroke tokens, and Visio HEX + `40%` transparency rules — zero generic defaults!
2. **Draw.io Editable Mermaid Mode:** Open `app.diagrams.net` -> `+` or `Arrange > Insert > Mermaid`. Paste Mermaid source and pick **`Diagram` mode** (NEVER `Image`!) so every shape stays editable; revise via **`Edit Mermaid Source`**.
3. **AI Text-to-Diagram & XML Guard:** Prompt for pure `<mxGraphModel>...</mxGraphModel>` XML or Mermaid (no prose/fences!) to prevent **`Invalid diagram data`** errors. AI libraries cover up to **44 diagram types**.
4. **MCP Automation:** Configure `drawio-mcp` (`npx -y drawio-mcp`) in `claude_desktop_config.json` (requires Node.js/`npx`), or `antigravity-drawio-mcp` via PyPI for Draw.io Desktop agents.
5. **Lucidchart Rollups & `<50 MB` / RTL:** Store raw numbers without units (`Time (mins)` = `5`), aggregate with `=SUM(DESCENDANTS., 'Time (mins)')` and `=PAGE. 'Total Time (mins)'`. Keep views `<= 15-25` nodes, `.vsdx` `< 50 MB`, and mirror Arabic RTL (`flowchart RL` / `View Direction > Right-to-Left`).

## Reference
- Full MCP configs, prompt templates, Lucidchart formulas, troubleshooting & video IDs: [ai-mermaid-lucidchart-rtl.md](./references/ai-mermaid-lucidchart-rtl.md)
