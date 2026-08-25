"""Validated contracts shared by ingestion, search, and API layers."""

from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    StringConstraints,
    field_validator,
)

NonEmptyString = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Sha256 = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]


class StrictModel(BaseModel):
    """Reject fields outside the documented contract."""

    model_config = ConfigDict(extra="forbid")


class SourceMetadata(StrictModel):
    """Provenance needed to reproduce a normalized record."""

    adapter: NonEmptyString
    source_url: HttpUrl
    retrieved_at: AwareDatetime
    content_sha256: Sha256
    raw_artifact_uri: NonEmptyString


class Vehicle(StrictModel):
    """Vehicle identity carried by a source record."""

    year: int = Field(ge=1886, le=2100)
    make: NonEmptyString
    model: NonEmptyString


class ExtractionMetadata(StrictModel):
    """How text was extracted and the confidence in that extraction."""

    method: Literal["api", "html", "pdf_text", "ocr"]
    ocr_used: bool
    quality_score: float = Field(ge=0.0, le=1.0)


class NormalizedDocument(StrictModel):
    """Source-independent document consumed by search and APIs."""

    schema_version: Literal["1"] = "1"
    document_id: NonEmptyString
    document_type: Literal["recall"]
    title: NonEmptyString
    body: NonEmptyString
    consequence: NonEmptyString | None = None
    remedy: NonEmptyString | None = None
    manufacturer: NonEmptyString | None = None
    vehicle: Vehicle
    components: list[NonEmptyString] = Field(min_length=1)
    published_at: date
    source: SourceMetadata
    extraction: ExtractionMetadata

    @field_validator("components")
    @classmethod
    def unique_components(cls, components: list[str]) -> list[str]:
        return list(dict.fromkeys(components))


class SearchFilters(StrictModel):
    make: str | None = None
    model: str | None = None
    year: int | None = Field(default=None, ge=1886, le=2100)
    component: str | None = None


class SearchHit(StrictModel):
    document: NormalizedDocument
    score: float
    highlights: list[str] = Field(default_factory=list)


class FacetBucket(StrictModel):
    value: str
    count: int


class SearchResponse(StrictModel):
    query: str
    total: int
    took_ms: int
    hits: list[SearchHit]
    facets: dict[str, list[FacetBucket]]


class IngestionReport(StrictModel):
    run_id: str
    started_at: datetime
    completed_at: datetime
    discovered: int
    indexed: int
    failed: int
    raw_artifact_uri: str
