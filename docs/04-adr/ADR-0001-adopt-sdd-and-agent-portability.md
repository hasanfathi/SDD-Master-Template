# ADR-0001: Adopt Agent-Portable Spec-Driven Development (SDD)

- **ID:** `ADR-0001`
- **Status:** `accepted`
- **Date:** `2026-12-29`
- **Owner:** `platform-lead`
- **Related:** `US-001`, `US-003`, `TECH-003`, `TECH-004`, `TECH-005`

## Context & Problem Statement
Modern engineering workflows involve switching between multiple AI coding agents (Claude Code, Antigravity, GitHub Copilot, Cursor, Codex) and human engineers across machines. Relying on vendor-specific chat memory or external trackers alone causes lost context, inconsistent patterns, drift between docs and code, and missing production-readiness controls.

## Decision Drivers
- Zero lock-in to any single AI agent or IDE.
- Instant session resumption after cloning the repository.
- Clear, enforceable 0-to-100 lifecycle gates from product framing to SRE operations.
- Minimal duplication of rules across agent config files.

## Options Considered
1. **Vendor-specific agent memory & duplicated rules** — Fast initially, but diverges quickly across tools and is invisible in Git history.
2. **External project tracker + wiki only** — Good for humans, poor for offline/clone-time AI agent context and prone to code drift.
3. **In-repo canonical SDD (`AGENTS.md` + thin adapters + `state/` + `work/` + `docs/`)** — Version-controlled, portable, diffable, CI-enforceable.

## Decision
Adopt **Option 3**: `AGENTS.md` serves as the single canonical AI-agent contract. Tool-specific files (`CLAUDE.md`, `.github/copilot-instructions.md`, `.cursor/rules/sdd.mdc`) stay minimal pointers. All project status, handoff briefings, specs, patterns, principles, ADRs, and tech stack records live in Git under version control.

## Consequences
### Positive
- Any engineer or AI agent can clone the repo, run `python3 scripts/sdd.py resume`, and continue accurately.
- Specs, decisions, and code evolve atomically in the same pull request.
- Lifecycle gates (`BOOT`, `G0`–`G7`) keep production readiness explicit.

### Negative / Tradeoffs
- Adds lightweight process discipline (updating `state/` and `work/*.json` at session checkpoints).
- Mitigated by `scripts/sdd.py` automation and concise, zero-bloat templates.
