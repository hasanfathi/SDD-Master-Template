# Risk Register

Track technical, product, security, compliance, and operational risks continuously across Gates `G0`–`G7`.

| ID | Category | Risk Description | Likelihood (L/M/H) | Impact (L/M/H) | Mitigation Plan | Trigger / Early Warning | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RSK-001` | Product | Unclear MVP scope causes architecture churn and rework | M | H | Enforce Gate `G0` PRD sign-off and explicit non-goals before coding | Repeated spec edits during implementation | `project-owner` | `open` |
| `RSK-002` | Delivery | Context loss when switching between AI agents or machines | M | M | Follow `AGENT_PROTOCOL.md`, keep `state/HANDOFF.md` & `work/*.json` synced | Agent duplicates work or violates ADRs | `platform-lead` | `mitigated` |
| `RSK-003` | Tech | Unapproved dependencies introduce license/CVE/lock-in debt | M | M | Enforce `DEPENDENCY_POLICY.md` + `tech_stack.json` review on PRs | Unlisted packages in lockfile diffs | `tech-lead` | `mitigated` |
| `RSK-004` | Security | Missing threat model causes late security redesign | L | H | Complete `THREAT_MODEL_STRIDE.md` before Gate `G3` exit | Unreviewed external endpoints or secrets | `security-lead` | `open` |
