# Approved Design & Architectural Patterns Catalog

Use the **simplest** pattern that solves the actual constraint. Document any new project-wide pattern here or in an ADR.

| Pattern | When to Use | When NOT to Use | Key Implementation Rule |
| :--- | :--- | :--- | :--- |
| **Modular Monolith** *(Default starting architecture)* | Early-to-mid scale, single team, strong transactional invariants | Independent team/scaling/compliance boundaries proven necessary | Enforce strict module boundaries so extraction remains feasible later |
| **Hexagonal / Ports & Adapters** | Core domain depends on volatile external APIs, DBs, LLMs, or hardware | Simple CRUD scripts with zero domain logic | Domain defines narrow interfaces; adapters live at edges and are contract-tested |
| **Repository / Unit of Work** | Domain needs testable persistence abstractions or multi-entity transactions | Thin pass-through wrappers that obscure needed SQL features | Keep queries explicit and avoid N+1; wrap multi-write invariants in one transaction |
| **Strategy / Adapter** | Multiple interchangeable providers/algorithms (payment, LLM, storage) | Single implementation with no realistic second provider | Validate provider capability & normalize errors at the adapter boundary |
| **Dependency Injection (Constructor)** | All services, clients, clocks, and random/ID generators | Deep magic reflection containers obscuring call graphs | Pass dependencies explicitly; inject clock for deterministic tests |
| **Timeout + Retry (Exp. Backoff + Jitter) + Circuit Breaker** | External network calls (HTTP, gRPC, DB, queues, LLM APIs) | Retrying non-idempotent writes without idempotency key or 4xx client errors | Cap total retry budget; differentiate retryable vs. fatal errors |
| **Transactional Outbox** | Must reliably publish an event *and* update DB state atomically | Single-system writes with no downstream event consumer | Write event row in same DB transaction; relay publishes idempotently |
| **Saga / Compensating Transaction** | Multi-service workflows where distributed 2PC is unavailable | Single-DB operations (use normal ACID transaction!) | Every step has idempotency key + documented compensating action |
| **CQRS (Lightweight)** | Read models diverge heavily from write invariants or require tuned projections | Basic apps where read/write share the same model | Start with SQL views/separate query functions before splitting stores |
| **Feature Flags** | Progressive rollout, kill switches, dark launches | Permanent branching logic kept forever | Every flag needs an owner and a removal task/expiry date |
| **Expand-and-Contract Migration** | Zero-downtime DB/API schema changes across running versions | Breaking local throwaway prototypes | Deploy additive schema → dual-read/write → backfill → cutover → drop old |
| **Strangler Fig** | Incremental replacement of legacy systems/modules | Greenfield modules with no legacy traffic | Route slices progressively with parity checks and instant fallback |
