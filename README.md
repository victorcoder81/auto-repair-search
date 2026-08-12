# Repair Intel Pipeline

An automotive document intelligence portfolio project: ingest permitted APIs, HTML, and PDFs; preserve raw evidence; normalize heterogeneous data; classify documents; index them in OpenSearch; and expose explainable search through FastAPI and React.

This project is designed to build and demonstrate the skills requested in a Senior Python data-ingestion role without claiming production scale that was not tested.

## Status

Planning and repository foundation. The first interview-ready vertical slice is defined in [the roadmap](docs/roadmap.md).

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

## Start here

1. Read [the architecture](docs/architecture.md).
2. Follow [the phased roadmap](docs/roadmap.md).
3. Use [the JD coverage matrix](docs/jd-coverage.md) to connect implementation work to interview evidence.
4. Keep all sources compliant with [the source governance policy](docs/source-governance.md).

## Scope boundaries

This repository will not circumvent CAPTCHAs, authentication, paywalls, or access controls. It will not claim petabyte-scale operation. Kubernetes, Spark/EMR, and managed AWS OpenSearch belong to the scaling design until they are actually deployed and tested.

## License

Code is licensed under MIT. Fixture data retains its original source license and must be documented in `fixtures/README.md` before it is committed.
