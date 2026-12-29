# Domain Pack: Embedded, Edge & IoT (`embedded-edge`)

Apply these controls alongside core SDD gates when targeting resource-constrained devices, edge nodes, or on-device agents.

- **Resource Budgets (Lock in `G1`):** Hard ceilings for RAM, Flash/disk, CPU utilization, thermal envelope, network bandwidth, and battery/power draw.
- **Offline-First & Flaky Links:** Local bounded ring buffer/queue, store-and-forward sync with deduplication keys, clock-skew tolerance, and graceful degraded operation without cloud connectivity.
- **OTA Updates & Safe Rollback:** Cryptographically signed firmware/artifact images, A/B partition or atomic swap, boot health check, automatic rollback on failed startup to prevent bricking.
- **Watchdog & Safe Mode:** Hardware/software watchdog timers, deterministic crash recovery, bounded local logging (no flash wear-out).
- **Device Identity & Secrets:** Per-device unique credentials/certs stored in secure element/keystore (no shared fleet master key), provisioning & revocation workflow.
