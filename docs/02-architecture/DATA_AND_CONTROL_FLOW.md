# Data & Control Flows

Document critical end-to-end flows, trust boundaries, transaction boundaries, and state machines.

## Critical Sequence Template
```mermaid
sequenceDiagram
  autonumber
  actor Client
  participant Edge as API / Entrypoint
  participant App as Domain Service
  participant Store as Database
  participant Ext as External Dependency

  Client->>Edge: Request (idempotency_key, trace_id)
  Edge->>App: AuthN/Z validated command
  App->>Store: Persist state transition
  App->>Ext: Timeout-bounded call (circuit breaker)
  Ext-->>App: Response / Error
  App-->>Client: Typed response or standard error envelope
```

## Sync vs. Async Boundary Rules
- **Synchronous:** Operations where the caller requires an immediate invariant decision or result within the latency budget.
- **Asynchronous (Queue / Event):** Slow I/O, fan-out notifications, retries, LLM/batch jobs — always idempotent, with dead-letter queue (DLQ) and poison-message policy.

## Core State Machines
Replace with real entity lifecycles (e.g., Job, Order, AgentRun, Session) specifying:
- Valid states
- Allowed transitions & guards
- Terminal states
- Retry / timeout / cancellation behavior
