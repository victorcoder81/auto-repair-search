# Auto Repair Search

> **Transparency note:** This project is 99% vibe-coded. Almost all implementation was
> generated collaboratively with AI coding agents under my direction, as part of a
> hands-on learning project.

A working automotive document-ingestion and search application. It preserves raw source
payloads, normalizes NHTSA-shaped recall records with Pydantic, indexes them behind a
search abstraction, and exposes a React interface with filters and source provenance.

## Run on this Windows machine

From the repository root:

```powershell
.\scripts\start.ps1
```

Open <http://127.0.0.1:8000>. This command starts a memory-capped OpenSearch container,
waits for it to become healthy, indexes six realistic sample records, and starts the app.
The header displays `OpenSearch 6` when the real search backend is active.

To work without Docker and conserve memory, use:

```powershell
.\scripts\start-memory.ps1
```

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

## OpenSearch controls

```powershell
.\scripts\start.ps1
# Press Ctrl+C to stop the web server, then free the OpenSearch memory:
.\scripts\stop-opensearch.ps1
```

OpenSearch is capped at a 512 MB Java heap and stores its index in a Docker volume. Docker
Desktop itself also consumes memory, so close it after practice on a modest machine. There
is no usage charge for running this stack locally.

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
