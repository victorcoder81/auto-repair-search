"""Ingestion orchestration kept independent from HTTP and search implementations."""

import json
from datetime import UTC, datetime
from uuid import uuid4

from auto_repair_search.models import IngestionReport, SourceMetadata
from auto_repair_search.normalization import normalize_nhtsa_recall
from auto_repair_search.raw_store import FileRawStore
from auto_repair_search.search import SearchRepository


class IngestionService:
    def __init__(self, raw_store: FileRawStore, search: SearchRepository) -> None:
        self.raw_store = raw_store
        self.search = search
        self.last_report: IngestionReport | None = None

    def ingest_nhtsa_payload(self, payload: dict, source_url: str) -> IngestionReport:
        started = datetime.now(UTC)
        raw_bytes = json.dumps(payload, sort_keys=True, ensure_ascii=True).encode("utf-8")
        artifact = self.raw_store.put(raw_bytes)
        source = SourceMetadata(
            adapter="nhtsa_recalls",
            source_url=source_url,
            retrieved_at=started,
            content_sha256=artifact.content_sha256,
            raw_artifact_uri=artifact.uri,
        )
        documents = []
        failures = 0
        for record in payload.get("results", []):
            try:
                documents.append(normalize_nhtsa_recall(record, source))
            except (KeyError, TypeError, ValueError):
                failures += 1
        self.search.replace_all(documents)
        report = IngestionReport(
            run_id=str(uuid4()),
            started_at=started,
            completed_at=datetime.now(UTC),
            discovered=len(payload.get("results", [])),
            indexed=len(documents),
            failed=failures,
            raw_artifact_uri=artifact.uri,
        )
        self.last_report = report
        return report
