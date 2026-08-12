# Repository guidance

## Goal

Build a small, complete, deeply understood data-ingestion and search system. Prefer demonstrable correctness, provenance, and failure handling over broad feature count.

## Constraints

- Keep daily Windows development usable on a modest machine.
- Cap local OpenSearch heap at 512 MB and do not require OpenSearch Dashboards.
- Keep Airflow behind an optional Compose profile.
- Preserve raw artifacts and make normalized records traceable to their source.
- Never add scraping behavior that bypasses access controls or violates a source policy.
- Never claim a scale, reliability level, or cloud deployment that was not measured.

## Engineering conventions

- Use explicit Pydantic contracts at ingestion boundaries.
- Make ingestion idempotent using stable source IDs and content hashes.
- Keep adapters separate from normalization, classification, and indexing.
- Add fixtures and contract tests with every source adapter.
- Use versioned OpenSearch indices behind an alias.
- Update `docs/data-contract.md` and `docs/capability-matrix.md` as behavior lands.
- Add an ADR for decisions that change a cross-component contract.

## Verification target

Before merging implementation work, run the relevant unit and contract tests, lint/type checks, and the smallest end-to-end path affected by the change. Record commands here once the toolchain is scaffolded.
