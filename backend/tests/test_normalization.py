import json
from datetime import UTC, date, datetime
from pathlib import Path

from auto_repair_search.models import SourceMetadata
from auto_repair_search.normalization import normalize_nhtsa_recall

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "nhtsa_recalls.json"


def test_normalizes_nhtsa_recall_into_shared_contract() -> None:
    payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    raw = payload["results"][0]
    content_hash = "a" * 64
    source = SourceMetadata(
        adapter="nhtsa_recalls",
        source_url="https://api.nhtsa.gov/recalls/recallsByVehicle",
        retrieved_at=datetime(2026, 8, 13, 10, 30, tzinfo=UTC),
        content_sha256=content_hash,
        raw_artifact_uri=f"raw://sha256/{content_hash}",
    )

    document = normalize_nhtsa_recall(raw, source)

    assert document.schema_version == "1"
    assert document.document_id == "nhtsa-recall:24V001000"
    assert document.document_type == "recall"
    assert document.title == "2019 Honda Civic: Service Brakes, Hydraulic"
    assert document.body == "A brake hose may become damaged and leak brake fluid."
    assert document.vehicle.year == 2019
    assert document.vehicle.make == "Honda"
    assert document.vehicle.model == "Civic"
    assert document.components == ["SERVICE BRAKES, HYDRAULIC"]
    assert document.published_at == date(2024, 1, 15)
    assert document.extraction.method == "api"
    assert document.extraction.ocr_used is False
    assert document.extraction.quality_score == 1.0
    assert document.source == source
