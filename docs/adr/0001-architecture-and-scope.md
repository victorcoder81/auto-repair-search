# ADR 0001: Architecture and scope

- Status: Accepted
- Date: 2026-08-13

## Decision

Build a monorepo with separate adapter, extraction, normalization, classification, indexing, API, and UI boundaries. Use a real single-node OpenSearch instance locally, keep Airflow optional, and use controlled fixtures for adversarial crawling scenarios.

## Consequences

The project demonstrates the requested technologies while remaining usable on modest Windows hardware. It favors an honest, observable vertical slice over simulated scale. Cloud-scale components are documented until they are genuinely deployed or tested.
