# Enterprise Mermaid Diagram Pack (5 Validated Starter Diagrams)

Copy-ready, parser-safe Mermaid source diagrams (`flowchart`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`, and architecture `flowchart TB`) following `visio-diagrams-agent-skills` `v1.1.0` rules.

---

## 1. Cross-Functional Swimlane Flowchart (Purchase Approval)

```mermaid
flowchart LR
    classDef startEnd fill:#0F172A,color:#FFFFFF,stroke:#0F172A
    classDef task fill:#FFFFFF,color:#0F172A,stroke:#185C37,stroke-width:1.5px
    classDef gate fill:#FEF3C7,color:#92400E,stroke:#D97706,stroke-width:1.5px

    subgraph REQ["Requester"]
        S(("Start: PO Request")):::startEnd --> A["Draft Request (SKU, Qty, Cost)"]:::task
    end

    subgraph FIN["Finance"]
        A --> G1{"Budget Available?"}:::gate
        G1 -->|"No"| R1["Return w/ Deficit Note"]:::task
        G1 -->|"Yes"| G2{"Amount >= 10,000?"}:::gate
        G2 -->|"Yes"| CFO["CFO Sign-Off"]:::task
    end

    subgraph PROC["Procurement"]
        G2 -->|"No"| PO["Issue Purchase Order"]:::task
        CFO --> PO
        PO --> E1(("End: PO Issued")):::startEnd
        R1 --> E2(("End: Rejected")):::startEnd
    end
```

---

## 2. API Sequence Diagram (Webhook Retry with Idempotency)

```mermaid
sequenceDiagram
    autonumber
    participant Client as Order App
    participant API as Billing API
    participant Queue as Job Queue
    participant ERP as ERP Ledger

    Client->>API: POST /invoices (Idempotency-Key)
    API->>API: Validate Schema & VAT (15%)
    alt Invalid Payload
        API-->>Client: 422 Unprocessable Entity
    else Valid Payload
        API->>Queue: Enqueue invoice.created
        API-->>Client: 202 Accepted (job_id)
        Queue->>ERP: Post Journal Entry
        alt Transient 5xx / Timeout
            ERP-->>Queue: 503 Unavailable
            Queue->>ERP: Exponential Backoff Retry (max 3)
        end
        ERP-->>Queue: 200 OK (entry_no)
    end
```

---

## 3. Relational ER Schema (Orders & Inventory — Crow's Foot)

```mermaid
erDiagram
    CUSTOMER ||--o{ SALES_ORDER : places
    SALES_ORDER ||--|{ ORDER_LINE : contains
    PRODUCT ||--o{ ORDER_LINE : referenced_in
    WAREHOUSE ||--o{ STOCK_MOVE : tracks
    PRODUCT ||--o{ STOCK_MOVE : adjusts

    CUSTOMER {
        string customer_id PK
        string legal_name
        string tax_id_text UK
        string country_iso
    }
    SALES_ORDER {
        string order_id PK
        string customer_id FK
        date order_date_iso
        string status
        decimal total_net
    }
    ORDER_LINE {
        string line_id PK
        string order_id FK
        string sku FK
        decimal qty
        decimal unit_price
    }
    PRODUCT {
        string sku PK
        string barcode_text UK
        string uom_base
        decimal reorder_level
    }
    WAREHOUSE {
        string wh_code PK
        string wh_name
    }
    STOCK_MOVE {
        string move_id PK
        string wh_code FK
        string sku FK
        decimal qty_signed
        date move_date
    }
```

---

## 4. State Machine (`stateDiagram-v2` — Support Ticket Lifecycle)

```mermaid
stateDiagram-v2
    [*] --> New : Ticket Created
    New --> Triaged : Assigned to Queue
    Triaged --> InProgress : Agent Starts Work
    InProgress --> WaitingCustomer : Needs Info
    WaitingCustomer --> InProgress : Customer Replies
    WaitingCustomer --> Closed : Auto-Close (7d Inactive)
    InProgress --> Resolved : Fix Verified
    Resolved --> Closed : Customer Confirmed
    Resolved --> InProgress : Reopened (<= 14d)
    Closed --> [*]
```

---

## 5. System Architecture Overview (Excel / BI / Cloud Sync)

```mermaid
flowchart TB
    classDef src fill:#E2E8F0,color:#0F172A,stroke:#475569
    classDef core fill:#DCFCE7,color:#14532D,stroke:#185C37,stroke-width:1.5px
    classDef out fill:#0F172A,color:#FFFFFF,stroke:#0F172A

    subgraph Sources["Operational Sources"]
        POS["POS / CSV Drops (UTF-8)"]:::src
        ERP["Odoo / Zoho / SAP Exports"]:::src
        FORMS["Google Forms / AppSheet"]:::src
    end

    subgraph Transform["Ingestion & Modeling"]
        PQ["Power Query ETL / Apps Script"]:::core
        WH["Clean Star Schema / BigQuery"]:::core
    end

    subgraph Consume["Executive Outputs"]
        XLS["Excel Company App (A4 PDF)"]:::out
        BI["Power BI / Looker Studio"]:::out
        ALERT["Teams / Chat / Email Alerts"]:::out
    end

    POS --> PQ
    ERP --> PQ
    FORMS --> PQ
    PQ --> WH
    WH --> XLS
    WH --> BI
    WH --> ALERT
```
