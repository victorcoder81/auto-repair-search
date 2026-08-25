# Auto Repair Search

A working automotive document-ingestion and search application. It preserves raw source
payloads, normalizes NHTSA-shaped recall records with Pydantic, indexes them behind a
search abstraction, and exposes a React interface with filters and source provenance.

## Run on this Windows machine

From the repository root:

```powershell
.\scripts\start.ps1
```

Open <http://127.0.0.1:8000>. The lightweight path uses the in-memory search engine and
six realistic sample records, so Docker and an internet connection are not required.

Run all available checks with:

```powershell
.\scripts\check.ps1
```

## Fresh-clone setup

Install Python 3.12 and Node.js 20+, then run:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
cd ..\frontend
corepack enable
pnpm install
pnpm build
cd ..
.\scripts\start.ps1
```

## Architecture

```text
NHTSA-shaped JSON
       |
       v
content-addressed raw store  -->  data/raw/<sha256>.json
       |
       v
Pydantic validation + normalization
       |
       v
SearchRepository  -->  in-memory search (default) or OpenSearch
       |
       v
HTTP API  -->  React search, filters, evidence, and ingestion status
```

The raw artifact and the search document are deliberately separate. Search contains the
clean fields users query; the raw file preserves the original evidence for debugging and
reprocessing.

## Optional FastAPI and OpenSearch path

The default server is intentionally light. To exercise the production-style adapters:

```powershell
docker compose -f infra\docker-compose.yml up -d
$env:SEARCH_BACKEND = "opensearch"
cd backend
.\.venv\Scripts\uvicorn.exe auto_repair_search.app:app --reload
```

OpenSearch is capped at a 512 MB Java heap. Stop it when finished with
`docker compose -f infra\docker-compose.yml down`. Docker Desktop is not required for the
default in-memory path.

## Implemented capabilities

- strict Pydantic contracts and deterministic NHTSA normalization
- content-addressed raw payload storage with SHA-256 provenance
- ranked full-text search, filters, facets, and document detail
- swappable in-memory and OpenSearch repositories
- FastAPI endpoints plus a dependency-light Windows server
- responsive React and TypeScript interface
- unit and API tests, Ruff formatting, and repeatable PowerShell commands

The sample records are synthetic NHTSA-shaped fixtures. A later ingestion adapter can call
the public NHTSA API without changing the normalization, storage, or search layers.

See [architecture](docs/architecture.md), [roadmap](docs/roadmap.md), and
[source governance](docs/source-governance.md) for the broader learning path.
