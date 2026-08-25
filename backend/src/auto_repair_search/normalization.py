"""Transform source-specific records into trusted domain models."""

from collections.abc import Mapping
from datetime import datetime
from typing import Any

from auto_repair_search.models import (
    ExtractionMetadata,
    NormalizedDocument,
    SourceMetadata,
    Vehicle,
)


def normalize_nhtsa_recall(raw: Mapping[str, Any], source: SourceMetadata) -> NormalizedDocument:
    """Normalize one NHTSA-shaped recall record without performing I/O."""

    year = int(raw["ModelYear"])
    make = str(raw["Make"]).strip().title()
    model = str(raw["Model"]).strip().title()
    component = str(raw["Component"]).strip()
    campaign_number = str(raw["NHTSACampaignNumber"]).strip()

    return NormalizedDocument(
        document_id=f"nhtsa-recall:{campaign_number}",
        document_type="recall",
        title=f"{year} {make} {model}: {component.title()}",
        body=str(raw["Summary"]).strip(),
        consequence=_optional_text(raw.get("Consequence")),
        remedy=_optional_text(raw.get("Remedy")),
        manufacturer=_optional_text(raw.get("Manufacturer")),
        vehicle=Vehicle(year=year, make=make, model=model),
        components=[component],
        published_at=datetime.strptime(str(raw["ReportReceivedDate"]), "%m/%d/%Y").date(),
        source=source,
        extraction=ExtractionMetadata(method="api", ocr_used=False, quality_score=1.0),
    )


def _optional_text(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None
