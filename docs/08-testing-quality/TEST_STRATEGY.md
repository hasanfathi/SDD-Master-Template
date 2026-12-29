# Test Strategy

## Test Pyramid & Release Bars
| Layer | Purpose | Speed / Scope | CI Gate |
| :--- | :--- | :--- | :--- |
| **Static Analysis & Lint** | Types, formatting, schema validation, `sdd.py validate` | Seconds | Mandatory every PR |
| **Unit Tests** | Domain logic, invariants, edge cases, pure functions | Fast (<30s), isolated | Mandatory every PR |
| **Contract Tests** | API/event/DB schema compliance, adapter normalization | Fast, hermetic/ephemeral | Mandatory every PR |
| **Integration Tests** | Real DB/queue/cache interactions & migrations | Minutes (containers/test DB) | Mandatory pre-merge/release |
| **End-to-End (E2E)** | Critical user journeys across deployed staging | Minutes, minimal & high-value | Mandatory pre-release |
| **Security Tests** | SAST, SCA/CVE scan, secret scan, DAST (if web/API) | Automated | Mandatory every PR / release |
| **Load / Performance** | Verify p95/p99 latency, throughput, memory leaks vs. SLO | Scheduled / pre-release | Mandatory Gate `G6` |
| **Resilience / Recovery** | Timeout, retry, circuit-breaker, backup restore drill | Pre-launch & periodic | Mandatory Gate `G7` |

## Testing Rules
- Every bug fix ships with a regression test that fails before the fix and passes after.
- Deterministic tests: inject clocks/random seeds, isolate state, zero reliance on live third-party networks in unit tests.
- **Flaky test policy:** Never ignore flaky failures permanently — quarantine with a tracked `TASK-*`, root-cause within 1 sprint, or delete obsolete tests.
