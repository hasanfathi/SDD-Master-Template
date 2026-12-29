# Domain Pack: AI / LLM Agent Systems (`ai-agent`)

Apply these controls alongside core SDD gates (`G1`–`G7`) when shipping LLM-powered agents or tool-calling workflows.

## 1. Evaluations (`EVAL-*`) & Regression Gates
- Maintain a versioned golden evaluation dataset (happy path, ambiguous prompts, tool-choice accuracy, adversarial/refusal cases).
- Run automated eval checks whenever prompts, models, retrieval, or tool schemas change.
- Define explicit pass thresholds (task success rate, groundedness/citation accuracy, refusal precision, max latency).

## 2. Prompt, Tool & Memory Governance
- Version system prompts and tool schemas in Git — never edit production prompts silently in a console.
- **Least-privilege tool matrix:** Every tool specifies read vs. write vs. irreversible action, parameter schema validation, timeout, and allowlist.
- **Human-in-the-loop (HITL):** Require explicit confirmation before destructive, financial, or external-communication tool calls.
- Cap maximum agent loop steps, retries, and context window tokens to prevent runaway loops and cost spikes.

## 3. AI-Specific Security (Add to `THREAT_MODEL_STRIDE.md`)
- Direct & indirect **prompt injection** defenses (separate trusted instructions from untrusted retrieved/user data).
- Output validation/sanitization before executing code, SQL, shell commands, or rendering HTML.
- PII redaction before sending data to external model APIs; verify provider retention/training policies.

## 4. Resilience & Cost Controls (Add to `FMEA` & `FINOPS`)
- Model provider fallback routing (primary → fallback) + graceful degradation on `429`/timeout.
- Per-user/tenant token & spend budgets, caching for repeated deterministic queries, and cost telemetry per run.
