# Auto Repair Search

An automotive document intelligence system: ingest permitted APIs, HTML, and PDFs; preserve raw evidence; normalize heterogeneous data; classify documents; index them in OpenSearch; and expose explainable search through FastAPI and React.

Auto Repair Search is a hands-on learning project for building reliable data-ingestion, document-processing, classification, and full-text search systems using automotive data.

## Status

Planning and repository foundation. The first complete learning milestone is defined in [the roadmap](docs/roadmap.md).

## Planned stack

- Python 3.12, Scrapy, FastAPI, Pydantic
- PyMuPDF with Tesseract OCR fallback
- OpenSearch with `opensearch-py`
- PostgreSQL for ingestion metadata
- React, TypeScript, and Vite
- Airflow as an optional Docker Compose profile
- pytest, Ruff, mypy, Playwright, and GitHub Actions

## Product flow

```text
NHTSA API + controlled HTML fixtures + public PDFs
                         |
              fetch / extract / OCR
                         |
              immutable raw artifacts
                         |
          normalize / classify / validate
                         |
                    OpenSearch
                         |
                 FastAPI + React
```

Daily Windows development will run Python and React natively while Docker runs only PostgreSQL and a memory-capped single-node OpenSearch instance. Airflow will be opt-in so a modest laptop is not carrying the entire stack continuously.

## Project documentation

- [Architecture](docs/architecture.md) describes component boundaries and the path from local development to distributed deployment.
- [Roadmap](docs/roadmap.md) defines phased implementation milestones and acceptance criteria.
- [Capability matrix](docs/capability-matrix.md) connects each technology to a practical exercise and verifiable outcome.
- [Source governance](docs/source-governance.md) defines the rules for permitted, respectful data collection.
- [System walkthrough](docs/system-walkthrough.md) provides a repeatable way to exercise and explain the complete system.

## Scope boundaries

This repository will not circumvent CAPTCHAs, authentication, paywalls, or access controls. The working deployment targets learning-scale datasets; the architecture separately documents how it would evolve for distributed, high-volume workloads. Kubernetes, Spark/EMR, and managed AWS OpenSearch remain design targets until they are actually deployed and tested.

## License

Code is licensed under MIT. Fixture data retains its original source license and must be documented in `fixtures/README.md` before it is committed.
