# visio-dfd-floorplans-and-c4-architecture — Reference Guide (`v2.0.0` Production)

Modeling standards for **Gane-Sarson Data Flow Diagrams (DFD)**, **Software/Database UML & ERD**, **scaled Metric/US Floor Plans**, and **4-level C4-PlantUML software architecture**.

---

## 1. Gane-Sarson Data Flow Diagrams (DFD) (`[1g9IES2nfvM]`, `[SRWjSGODBeg]`)

### Visio Setup
- `File > New > Categories > Software and Database > Data Flow Diagram > Create` (`[1g9IES2nfvM]`).
- Load the **Gane-Sarson** stencil (`4` core shapes only, `[SRWjSGODBeg]`):

| Shape | Meaning | Naming Rule | Example |
| :--- | :--- | :--- | :--- |
| **External Entity / Interactor** | Person or external system sending/receiving data | Noun | `Customer`, `Payment Gateway` |
| **Process** | Transforms incoming data to outgoing data | Verb + Noun | `Place Order`, `Ship Order`, `Issue Invoice` |
| **Data Store** | Open-ended rectangle storing persistent records | Plural Noun / Table | `Orders`, `Booking Table`, `Invoice Table` |
| **Data Flow** | Arrow carrying data payload between elements | Data Payload Noun | `Order details`, `Confirmed order`, `Pick list` |

### 3 Mandatory DFD Rules (`[SRWjSGODBeg]`)
1. **Every arrow (Data Flow) MUST be labeled** with the exact data moving across it (never blank arrows!).
2. **NO direct Entity <-> Entity or Store <-> Store flows** — data MUST pass through a **Process** that transforms/routes it.
3. **Every Process MUST have >= 1 incoming flow AND >= 1 outgoing flow** (zero "black holes" or "miracles"!).

---

## 2. Software / Database UML & ERD (`[EuWLS-s5zbY]`, `[UqnNPJywJnM]`, `[hktyW5Lp0Vo]`)

- **Database Notation (Crow's Foot):**
  - `||--o{` (`1:0..*`), `||--|{` (`1:1..*`), `||--||` (`1:1`), `}o--o{` (`M:N` — **must** resolve via junction table before SQL/Access implementation!).
  - Explicitly annotate **`PK`**, **`FK`**, **`UK`**, and SQL data types (`INT`, `VARCHAR`, `DECIMAL(12,2)`, `DATE`).
- **Sample Domain Blueprint (Library / Procurement ERD):**
  - Core entities: `Member`, `Book`, `Author`, `Loan` (with junction table `Book_Author` for M:N).
- **UML Use:** Keep UML Class/Component diagrams tied to real code modules; prefer Mermaid `sequenceDiagram` / `classDiagram` for Git-living specs.

---

## 3. Scaled Metric / US Floor Plans (`[TiOhIPf3hzA]`, `[SAWG8PodUos]`, `[vbDCEIyL5To]`)

1. `File > New >` search **`floor plan`** or **`home plan`** (`[TiOhIPf3hzA]`).
2. Select measurement system up front: **Metric Units** (`mm`/`cm`/`m`) or **US Units** (`ft`/`in`).
3. Verify **Drawing Scale** in `Design > Page Setup > Drawing Scale` *before* placing walls, doors, or furniture (`[vbDCEIyL5To]`).
4. Use room **Spaces / Area** shapes to compute total square footage / square meters automatically (e.g., flooring, HVAC, or office capacity planning).
5. **Visio Online `<50 MB` Rule:** Flatten heavy imported CAD `.dwg` layers to a `150 DPI` background PNG before uploading `.vsdx` to SharePoint/Teams.
6. **Arabic RTL Rule:** Keep **scale bars, north arrows, and numeric dimensions (`m²`, `ft²`) unmirrored** in Western digits while translating room titles.

---

## 4. C4-PlantUML Software Architecture (`4` Strict Levels) (`[Tf3eNaB-LGs]`, `[n-e1FDAtBuM]`, `[qGsQolMh9zE]`)

Starter template: [`../../../templates/c4_context_starter.puml`](../../../templates/c4_context_starter.puml).

| Level | Audience | Shows | Key Macros (`C4-PlantUML`) |
| :---: | :--- | :--- | :--- |
| **1. Context** | Executives, PMs, Devs | Users + Target System + External Systems | `Person`, `Person_Ext`, `System`, `System_Ext`, `Rel` |
| **2. Containers** | Architects, Devs, Ops | Web app, API, DB, Cache, Queues + protocols/ports | `Container`, `ContainerDb`, `ContainerQueue`, `Rel` |
| **3. Components** | Engineers | Internal services, controllers, repositories inside 1 Container | `Component`, `Rel` |
| **4. Code** | Implementers | Class/ER/Sequence detail (auto-generate from IDE/code!) | Standard UML / Mermaid |

### Minimal C4 Context Example (`[n-e1FDAtBuM]`)
```plantuml
@startuml blogging-context
!includeurl https://raw.githubusercontent.com/RicardoNiepel/C4-PlantUML/release/1/C4_Context.puml
title Blogging Context

Person(author, "Author")
Person_Ext(reader, "Reader")
System(blog, "Acme Blog")

Rel(author, blog, "Create Post", "http")
Rel(reader, blog, "Read Post", "https")
@enduml
```
*Offline / Air-Gapped Tip:* Vendor `C4_Context.puml` locally in your repo instead of `!includeurl` when CI runners lack outbound GitHub access.

---

## 5. Pre-Release QA Checklist
- [ ] DFD uses **Gane-Sarson** 4 shapes with 0 blank flows, 0 black holes, 0 Entity-to-Entity jumps.
- [ ] ERD marks `PK`/`FK`/`UK` and resolves all `M:N` links via junction tables.
- [ ] Floor Plan scale locked before drawing; dimensions & area totals spot-checked.
- [ ] C4 diagrams annotate protocol & port (`https`, `TCP`, `443`, `5432`) and balance `@startuml` / `@enduml`.

---

## 6. Verified Video Sources
- `[1g9IES2nfvM]` — How to create a Data Flow Diagram in Microsoft Visio
- `[SRWjSGODBeg]` — How to make a DFD in Visio step by step (Gane-Sarson stencil & 3 rules)
- `[EuWLS-s5zbY]` — Visio for Business Analysts – Full Course (DFD, ERD, Swimlanes)
- `[UqnNPJywJnM]` — Software & Database ERD/UML in Visio
- `[hktyW5Lp0Vo]` — ERD primary/foreign keys & SQL export patterns
- `[TiOhIPf3hzA]`, `[SAWG8PodUos]`, `[vbDCEIyL5To]` — Floor Plans, walls, doors & area calculation in Visio
- `[Tf3eNaB-LGs]`, `[n-e1FDAtBuM]` — C4 Architecture Model & C4-PlantUML 4 levels
- `[qGsQolMh9zE]` — Flowchart & microservices architecture ports/protocols
