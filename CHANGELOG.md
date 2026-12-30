# Changelog

All notable changes to this repository follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]
### Added
- Agent-portable Spec-Driven Development (SDD) template (`AGENTS.md`, thin adapters, `state/`, `work/`).
- Complete 12-level Definition of Ready/Done (`dod_checklist.json`) and 9 executable workflows (`WF-01`..`WF-09`).
- Pre-development planning layer (`PLAN-*`, detailed `US-*` dossiers, `SCN-*` scenarios, auto-generated `planning/INDEX.md`).
- Canonical source folders (`src/backend`, `src/frontend`, `src/shared`) and spec area folders (`docs/06-specs-contracts/specs/` + `contracts/`).
- Zero-dependency `scripts/sdd.py` CLI (`resume`, `status`, `next`, `context`, `trace`, `impact`, `find`, `start`, `complete`, `block`, `init`, `dod`, `workflow`, `doctor`, `checkpoint`, `validate`, `sync`, `new-*`).
- Mandatory Per-Change Synchronization Loop (`AGENTS.md` §4 + thin adapters + `AGENT_PROTOCOL.md` + `WF-02` + `DOD-TK-10`/`DOD-PR-06`) ensuring every prompt that changes files updates project info, tasks, plans, and all related `.md` docs.
- Optional modular domain packs under `docs/packs/` (`ai-agent`, `web-saas`, `embedded-edge`, `data-ml`).
- Day-1 hygiene files (`.editorconfig`, `.gitattributes`, `CODEOWNERS`, `.env.example`), `DECISIONS_QUEUE.md`, and `FINOPS_AND_COST_GUARDRAILS.md`.
