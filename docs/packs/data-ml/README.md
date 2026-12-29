# Domain Pack: Data & ML Pipelines (`data-ml`)

Apply these controls alongside core SDD gates when building ETL/streaming pipelines, analytics stores, or ML training/serving systems.

- **Data Contracts:** Explicit schema, nullability, freshness SLA, and volume bounds at every source/sink boundary; quarantine bad records (DLQ) rather than corrupting downstream tables.
- **Idempotent Backfills:** Partition-scoped, rerunnable jobs producing deterministic outputs on replay.
- **Data Lineage & Retention:** Track source → transform → feature/table → consumer; honor PII deletion/anonymization requests across derived datasets.
- **ML Evaluation & Model Cards:** Document dataset version, train/val/test split hygiene (no leakage), baseline vs. target metrics, known failure slices, and fairness/bias checks.
- **Production Monitoring:** Alert on schema drift, null-rate spikes, distribution/feature drift, latency, and stale freshness SLAs.
