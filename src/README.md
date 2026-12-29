# Application Source Layout (`src/`)

Every production module inside `src/` must trace back to an approved spec in [`docs/06-specs-contracts/specs/`](../docs/06-specs-contracts/README.md) and obey [`docs/03-patterns-principles/CODING_AND_API_STANDARDS.md`](../docs/03-patterns-principles/CODING_AND_API_STANDARDS.md).

```text
src/
├── backend/       # Empty — scaffold structure once backend runtime/framework is approved in G1
├── frontend/      # Empty — scaffold structure once frontend framework is approved in G1
└── shared/        # Cross-boundary contracts, DTO schemas, generated types (NO business logic)
```

## Recommended Starting Layout (Once Tech Stack Is Approved)
- **`src/backend/` (Clean / Hexagonal):** `domain/` → `application/` → `transport/`, with `infrastructure/` implementing domain ports, plus `tests/`.
- **`src/frontend/` (Feature-Sliced):** `app/`, `features/`, `components/`, `services/`, plus `tests/`.

> Do not scaffold framework boilerplate (e.g., `package.json`, `pyproject.toml`, `go.mod`) until the target runtime and framework are approved in [`docs/05-tech-stack/tech_stack.json`](../docs/05-tech-stack/tech_stack.json) with an accepted ADR.
