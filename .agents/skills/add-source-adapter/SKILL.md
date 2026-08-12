---
name: add-source-adapter
description: Add or modify ingestion adapters in Auto Repair Search for APIs, HTML/Scrapy sources, or PDFs. Use when onboarding a data source, changing acquisition or extraction behavior, adding fixtures, or evolving fields produced by an adapter.
---

# Add Source Adapter

1. Read `docs/source-governance.md` and confirm the source is permitted. Stop when terms, access boundaries, or redistribution rights are unclear.
2. Record the source contract: stable identifiers, pagination, rate guidance, update behavior, content types, and expected failures.
3. Keep acquisition separate from extraction and normalization. Preserve response bytes and retrieval metadata before transforming them.
4. Address raw artifacts by SHA-256 and make safe reruns idempotent.
5. Add small licensed or synthetic fixtures for success, empty, malformed, duplicate, throttled, and retryable cases that apply.
6. Map into the versioned Pydantic contract. Never guess missing source facts; keep model-derived fields distinct.
7. Add adapter contract tests covering provenance, stable IDs, normalization, and failure isolation.
8. Update `fixtures/README.md`, `docs/data-contract.md`, and `docs/capability-matrix.md` when their claims or contracts change.
9. Run the relevant unit, contract, lint, type, and end-to-end checks. Report any verification that could not run.

Do not implement CAPTCHA bypass, authentication bypass, paywall avoidance, proxy evasion, or behavior prohibited by the source policy.
