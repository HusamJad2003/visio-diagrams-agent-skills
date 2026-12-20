---
name: visio-diagrams-orchestrator
description: Router for Microsoft Visio, draw.io, Google Drawings, and Git-native Mermaid diagrams.
---

# visio-diagrams-orchestrator *(v1.1.0 — Experimental)*

Discovery-first router across **Microsoft Visio**, **diagrams.net (draw.io)**, **Google Drawings**, and **Git-native Mermaid**.

## STOP & ASK — 6-Dimension Discovery Gate
Before drafting any diagram, ask the user (skip only if they say *"use defaults"*):
1. **Diagram Type & Purpose:** Swimlane BPMN, org chart, ERD, sequence, state machine, or system architecture?
2. **Primary Platform & Editability:** Git/Markdown (`Mermaid`), Visio (`.vsdx`), draw.io (`.drawio`), or Google Drawings/Slides?
3. **Audience & Output:** Executive deck, compliance audit SOP, engineering RFC, or print (`A4`/`A3`/`Letter`)?
4. **Language & Direction:** English LTR, Arabic RTL (`dir="rtl"` / right-to-left flow), or bilingual labels?
5. **Scale & Complexity:** Node/swimlane count (guard Visio Online `<50 MB` file cap & readability splits)?
6. **Data Source & Branding:** Manual brief, CSV/Excel org/process table, brand HEX colors, or existing `.vsdx`/XML?

## Core Dual-Platform Rules
- Prefer **Mermaid** in Git/Markdown for living software & architecture diagrams; use **Visio / draw.io** for printable BPMN swimlanes and compliance SOPs (`<50 MB` Visio Online ceiling).
- Every decision diamond needs labeled **Yes / No** (or explicit condition) branches; zero orphan nodes or dangling connectors.

## Full Reference
- [playbook-and-videos.md](./references/playbook-and-videos.md) — Platform matrix, official limits, Arabic RTL layout rules, troubleshooting & top videos.
- Ecosystem Index: [`../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)
