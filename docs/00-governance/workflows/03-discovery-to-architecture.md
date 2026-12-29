# WF-03: Discovery → Architecture (`G0 → G1`)

- **Trigger:** Project initialized (`WF-01` done) or major new product initiative entering discovery.
- **Owner:** `project-owner` + `tech-lead`
- **Gates Covered:** `PH-02` (`G0`) and `PH-03` (`G1`)

## Stage A — Product Framing (`PH-02` / `G0`)
1. Complete `docs/01-product/PRD_TEMPLATE.md` (rename or keep path aligned with `spec_refs`): problem, personas, measurable KPIs, MVP scope, **explicit non-goals**, constraints, assumptions.
2. Assign immutable `REQ-F-*` and `REQ-NF-*` IDs in `docs/01-product/REQUIREMENTS.md` with MoSCoW priorities.
3. Record top product/technical/security/schedule risks in `docs/01-product/RISK_REGISTER.md`.
4. Link `EPIC-*` items in `work/epics.json` to `req_refs`.
5. Audit Gate `G0` exit criteria:
   ```bash
   python3 scripts/sdd.py dod phase PH-02
   ```

## Stage B — System Architecture & Stack (`PH-03` / `G1`)
1. Update C4 Context & Container Mermaid diagrams in `docs/02-architecture/README.md`.
2. Draw key request/event sequence diagrams and state machines in `docs/02-architecture/DATA_AND_CONTROL_FLOW.md`.
3. Fill `docs/02-architecture/FAILURE_MODES_FMEA.md` for every external dependency, DB, queue, and deployment risk.
4. For every major technology or pattern choice, create an ADR:
   ```bash
   python3 scripts/sdd.py new-adr "Choose Primary Runtime and Framework"
   ```
   Follow `docs/00-governance/DEFINITION_OF_READY_DONE.md` §7 (≥2 options, tradeoffs).
5. Replace `TBD` entries in `docs/05-tech-stack/tech_stack.json` with pinned versions, `approved` status, owners, and `adr_refs`.
6. Run `make verify` and audit `G1`:
   ```bash
   python3 scripts/sdd.py dod phase PH-03
   ```

## Exit Gate / DoD
- [ ] All Must-have `REQ-*` IDs defined and linked.
- [ ] C4, data flows, FMEA, accepted ADRs, and approved `tech_stack.json` agree.
- [ ] Zero `TBD` production runtime/DB technologies before entering `PH-07`.
- [ ] Next step routed to [WF-04: Feature Delivery](04-feature-delivery.md).
