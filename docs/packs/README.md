# Optional Domain Add-On Packs (`docs/packs/`)

Keep core SDD lean — activate **only** the pack(s) that match the project you are building via:

```bash
python3 scripts/sdd.py init --name "MyProject" --slug "my-project" --summary "..." --packs ai-agent,web-saas
```

| Pack ID | Guide | Use When Building |
| :--- | :--- | :--- |
| **`ai-agent`** | [ai-agent/README.md](ai-agent/README.md) | LLM/AI agents, RAG, tool-calling assistants, embedded copilots |
| **`web-saas`** | [web-saas/README.md](web-saas/README.md) | Multi-tenant web apps, REST/GraphQL APIs, SaaS products |
| **`embedded-edge`** | [embedded-edge/README.md](embedded-edge/README.md) | IoT, firmware, edge/on-device AI, hardware-constrained runtimes |
| **`data-ml`** | [data-ml/README.md](data-ml/README.md) | ETL pipelines, analytics platforms, ML training/inference services |
