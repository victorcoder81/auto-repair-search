# Roadmap

## Phase 0: Foundation (2-3 hours)

- Establish monorepo layout, Compose services, quality tools, CI, and Windows setup.
- Add architecture, data contract, source governance, and capability documentation.
- Exit: a fresh Windows clone can start the foundation using documented commands.

## Phase 1: Searchable vertical slice (8-12 hours)

- Import one NHTSA API source and preserve its raw response.
- Normalize with Pydantic and bulk-index through an explicit OpenSearch mapping and alias.
- Add FastAPI search with filters, facets, highlights, and source evidence.
- Add a focused React search UI.
- Exit: a vehicle/problem query returns explainable results traceable to raw evidence.

This is the first complete learning milestone. Finish it before expanding scope so each later technology builds on a working system.

## Phase 2: Heterogeneous ingestion (8-12 hours)

- Add a Scrapy adapter for controlled HTML fixtures.
- Add PDF extraction and single-worker OCR fallback.
- Add checksums, deduplication, retries, dead-letter records, and data-quality reporting.
- Exit: API, HTML, text PDF, and scanned PDF converge on the same contract.

## Phase 3: Search engineering (6-10 hours)

- Add automotive fields, analyzers, synonyms, boosts, filters, facets, and snippets.
- Add alias-based zero-downtime reindexing.
- Commit relevance judgments and measurable search tests.
- Exit: tests show why the mapping and query design improve expected results.

## Phase 4: Classification and orchestration (8-12 hours)

- Add a lightweight local classifier with versioned labels and evaluation metrics.
- Add an Airflow DAG with safe retries, incremental runs, and pipeline reporting.
- Exit: one DAG run ingests, classifies, indexes, and reports failures.

## Phase 5: Hosting and production story (6-10 hours)

- Add production images, Caddy HTTPS, health/readiness checks, backups, and structured logs.
- Keep ingestion/admin routes private and expose a read-only demo.
- Document AWS, Kubernetes, OpenSearch, and Spark evolution; add a small load test.
- Exit: a deterministic seed command restores the demo after a restart.

Estimated effort: 15-20 focused hours for the first complete milestone and 40-55 hours for the full learning path.
