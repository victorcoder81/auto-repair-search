from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from auto_repair_search.models import ExtractionMetadata, SourceMetadata, Vehicle


def test_source_metadata_accepts_reproducible_provenance() -> None:
    source = SourceMetadata(
        adapter="nhtsa_recalls",
        source_url="https://api.nhtsa.gov/recalls/recallsByVehicle",
        retrieved_at=datetime(2026, 8, 13, 10, 30, tzinfo=UTC),
        content_sha256="a" * 64,
        raw_artifact_uri="raw://sha256/" + "a" * 64,
    )

    assert source.adapter == "nhtsa_recalls"
    assert str(source.source_url).startswith("https://api.nhtsa.gov/")


@pytest.mark.parametrize("year", [1885, 2200])
def test_vehicle_rejects_implausible_years(year: int) -> None:
    with pytest.raises(ValidationError):
        Vehicle(year=year, make="Honda", model="Civic")


def test_vehicle_normalizes_surrounding_whitespace() -> None:
    vehicle = Vehicle(year=2019, make="  Honda ", model=" Civic  ")

    assert vehicle.make == "Honda"
    assert vehicle.model == "Civic"


def test_extraction_quality_is_bounded() -> None:
    with pytest.raises(ValidationError):
        ExtractionMetadata(method="api", ocr_used=False, quality_score=1.1)


def test_models_reject_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        Vehicle(year=2019, make="Honda", model="Civic", colour="blue")
