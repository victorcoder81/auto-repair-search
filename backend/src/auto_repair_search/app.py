"""FastAPI application for ingestion, search, and provenance."""

import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from auto_repair_search.ingestion import IngestionService
from auto_repair_search.models import (
    IngestionReport,
    NormalizedDocument,
    SearchFilters,
    SearchResponse,
)
from auto_repair_search.raw_store import FileRawStore
from auto_repair_search.sample_data import SAMPLE_NHTSA_PAYLOAD
from auto_repair_search.search import MemorySearchRepository, SearchRepository


def build_search_repository() -> SearchRepository:
    if os.getenv("SEARCH_BACKEND", "memory") == "opensearch":
        from auto_repair_search.opensearch_repository import OpenSearchRepository

        return OpenSearchRepository(os.getenv("OPENSEARCH_URL", "http://localhost:9200"))
    return MemorySearchRepository()


search_repository = build_search_repository()
raw_store = FileRawStore(Path(os.getenv("RAW_DATA_PATH", "data/raw")))
ingestion_service = IngestionService(raw_store, search_repository)


@asynccontextmanager
async def lifespan(_: FastAPI):
    if search_repository.count() == 0:
        ingestion_service.ingest_nhtsa_payload(
            SAMPLE_NHTSA_PAYLOAD,
            "https://api.nhtsa.gov/recalls/recallsByVehicle",
        )
    yield


app = FastAPI(title="Auto Repair Search API", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, str | int]:
    return {
        "status": "ok",
        "search_backend": os.getenv("SEARCH_BACKEND", "memory"),
        "documents": search_repository.count(),
    }


@app.get("/api/search", response_model=SearchResponse)
def search_documents(
    q: str = "",
    make: str | None = None,
    model: str | None = None,
    year: int | None = Query(default=None, ge=1886, le=2100),
    component: str | None = None,
) -> SearchResponse:
    return search_repository.search(
        q, SearchFilters(make=make, model=model, year=year, component=component)
    )


@app.get("/api/documents/{document_id:path}", response_model=NormalizedDocument)
def get_document(document_id: str) -> NormalizedDocument:
    document = search_repository.get(document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@app.get("/api/ingestion/latest", response_model=IngestionReport | None)
def latest_ingestion() -> IngestionReport | None:
    return ingestion_service.last_report


@app.post("/api/ingestion/seed", response_model=IngestionReport)
def seed_data() -> IngestionReport:
    return ingestion_service.ingest_nhtsa_payload(
        SAMPLE_NHTSA_PAYLOAD, "https://api.nhtsa.gov/recalls/recallsByVehicle"
    )
