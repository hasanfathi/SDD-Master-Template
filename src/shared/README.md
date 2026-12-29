# Shared Contracts & Types (`src/shared/`)

Contains **only** cross-boundary, runtime-safe definitions shared between `backend/` and `frontend/` (e.g., generated OpenAPI types, JSON Schema constants, canonical error codes matching `ERROR_TAXONOMY.md`).

- **Allowed:** Schemas, DTOs, error code enums, pure format constants.
- **Forbidden:** Secrets, server-only config, DB models, or backend domain logic.
