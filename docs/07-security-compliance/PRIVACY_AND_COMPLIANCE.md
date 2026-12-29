# Data Privacy, Classification & Supply-Chain Security

## Data Classification
| Tier | Examples | Storage & Transit | Logging Allowed? | Retention |
| :--- | :--- | :--- | :--- | :--- |
| **Public** | Marketing copy, public docs | Standard | Yes | Indefinite |
| **Internal** | Operational metrics, non-sensitive config | Encrypted in transit | Yes | Policy-defined |
| **Confidential** | Customer data, business records, emails/PII | Encrypted in transit & at rest | **Masked/redacted only** | Minimal necessary + delete workflow |
| **Restricted** | Secrets, private keys, tokens, payment credentials | Secret manager / KMS / vault | **NEVER** | Rotate / ephemeral |

## Compliance & Privacy Checklist
- Identify applicable regulations (e.g., GDPR, CCPA, SOC 2, HIPAA, ISO 27001) during `G0`/`G3`.
- Minimize collected PII; document export/deletion workflows if user data is stored.
- Retain security/audit logs tamper-evidently for the required compliance window.

## Software Supply-Chain Security
- Pin dependencies with committed lockfiles; pin CI actions & container base images by digest/version.
- Run automated SCA (dependency CVE scan), SAST, and secret scanning in CI.
- Generate SBOM (Software Bill of Materials) for production release artifacts when required.
