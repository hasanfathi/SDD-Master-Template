# 02 — System Architecture

> **Gate:** `G1` — Populate with actual system boundaries once `PH-02` (`G0`) requirements are finalized.

## C4 Level 1 — System Context (Template)
```mermaid
flowchart LR
  User["User / Client"] -->|"HTTPS / API"| System["Target System (TBD)"]
  System -->|"External Calls"| Ext["External APIs / LLM / Providers (TBD)"]
  System -->|"Telemetry"| Obs["Observability Backend (OTel)"]
```

## C4 Level 2 — Container Diagram (Template)
```mermaid
flowchart TB
  subgraph Boundary["System Trust Boundary"]
    API["API / Gateway / Agent Runtime"]
    Worker["Background Worker (if async)"]
    DB[("Primary Data Store")]
    Cache[("Cache / Queue (if needed)")]
  end
  API --> DB
  API --> Cache
  Cache --> Worker
  Worker --> DB
```

## Architecture Sub-Documents
- [DATA_AND_CONTROL_FLOW.md](DATA_AND_CONTROL_FLOW.md) — Key request/event sequence diagrams and domain state machines.
- [FAILURE_MODES_FMEA.md](FAILURE_MODES_FMEA.md) — Failure mode & effects analysis for every component and external dependency.

## Architectural Constraints & Capacity Envelope
| Dimension | Target / Budget | Notes |
| :--- | :--- | :--- |
| Expected Peak RPS / Throughput | TBD | Define during `G1` |
| Data Volume (Year 1 / Year 3) | TBD | Include retention & growth |
| Target Deployment Topology | TBD | Single-region / multi-AZ / edge / embedded |
| Hard Latency Budget (p95 / p99) | TBD | Break down per hop |
