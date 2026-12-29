# WF-06: Architecture Change, ADR & Spec-Drift Workflow

- **Trigger:** Discovery of a missing edge case, conflicting requirement, new external dependency, or better architectural approach during implementation.
- **Owner:** `tech-lead` (or proposing engineer/agent)
- **Hard Rule:** **Never** silently diverge from accepted ADRs or approved specs in code.

## Steps
1. **Pause Coding** on the diverging slice immediately.
2. **Classify the Change:**
   - **Minor spec clarification** (non-breaking edge case inside existing architecture) → update `SPEC-*` and affected `AC-*` directly.
   - **Breaking contract / new dependency / architectural shift** → requires a new `ADR-*`.
3. **Draft the ADR:**
   ```bash
   python3 scripts/sdd.py new-adr "<Imperative Decision Title>"
   ```
   Complete Context, Decision Drivers, ≥2 Options, Decision, and Consequences/Mitigations.
4. **Impact Analysis:**
   - Update `docs/05-tech-stack/tech_stack.json` if any technology is added, upgraded, held, or deprecated.
   - If replacing an earlier decision, update the old ADR's status to `` `superseded by ADR-XXXX` `` (never delete historical ADRs!).
   - Update affected `SPEC-*`, `REQ-*`, `US-*`, `AC-*`, `TASK-*`, and `TEST_MATRIX.md` links.
5. **Approve & Resume:**
   - Set ADR status to `` `accepted` `` once reviewed against `python3 scripts/sdd.py dod adr`.
   - Run `make verify` (automatically refreshes `docs/04-adr/README.md`, `TECH_STACK.md`, and `STATUS.md`).
   - Resume [WF-04: Feature Delivery](04-feature-delivery.md).

## Exit Gate / DoD
- [ ] Zero divergence between code, `SPEC-*`, accepted `ADR-*`, and `tech_stack.json`.
- [ ] Superseded ADRs remain intact with cross-link.
- [ ] `make verify` exits `0`.
