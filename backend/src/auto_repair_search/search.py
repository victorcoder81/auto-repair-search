"""Search backend contract and an offline implementation."""

import re
from abc import ABC, abstractmethod
from collections import Counter
from time import perf_counter

from auto_repair_search.models import (
    FacetBucket,
    NormalizedDocument,
    SearchFilters,
    SearchHit,
    SearchResponse,
)

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


class SearchRepository(ABC):
    @abstractmethod
    def replace_all(self, documents: list[NormalizedDocument]) -> None: ...
    @abstractmethod
    def get(self, document_id: str) -> NormalizedDocument | None: ...
    @abstractmethod
    def search(self, query: str, filters: SearchFilters) -> SearchResponse: ...
    @abstractmethod
    def count(self) -> int: ...


class MemorySearchRepository(SearchRepository):
    def __init__(self) -> None:
        self._documents: dict[str, NormalizedDocument] = {}

    def replace_all(self, documents: list[NormalizedDocument]) -> None:
        self._documents = {document.document_id: document for document in documents}

    def get(self, document_id: str) -> NormalizedDocument | None:
        return self._documents.get(document_id)

    def count(self) -> int:
        return len(self._documents)

    def search(self, query: str, filters: SearchFilters) -> SearchResponse:
        started = perf_counter()
        tokens = TOKEN_PATTERN.findall(query.lower())
        candidates = [doc for doc in self._documents.values() if _matches_filters(doc, filters)]
        ranked = []
        for document in candidates:
            score = _score(document, tokens)
            if tokens and score == 0:
                continue
            ranked.append(
                SearchHit(document=document, score=score, highlights=_highlights(document, tokens))
            )
        ranked.sort(key=lambda hit: (-hit.score, -hit.document.published_at.toordinal()))
        return SearchResponse(
            query=query,
            total=len(ranked),
            took_ms=max(1, round((perf_counter() - started) * 1000)),
            hits=ranked,
            facets=_facets(candidates),
        )


def _matches_filters(document: NormalizedDocument, filters: SearchFilters) -> bool:
    if filters.make and document.vehicle.make.lower() != filters.make.lower():
        return False
    if filters.model and document.vehicle.model.lower() != filters.model.lower():
        return False
    if filters.year and document.vehicle.year != filters.year:
        return False
    return not (
        filters.component
        and not any(filters.component.lower() in value.lower() for value in document.components)
    )


def _score(document: NormalizedDocument, tokens: list[str]) -> float:
    if not tokens:
        return 1.0
    text = " ".join(
        [
            f"{document.title} " * 4,
            f"{document.vehicle.make} {document.vehicle.model} " * 3,
            " ".join(document.components) * 3,
            document.body,
            document.consequence or "",
            document.remedy or "",
        ]
    ).lower()
    return float(sum(text.count(token) for token in tokens))


def _highlights(document: NormalizedDocument, tokens: list[str]) -> list[str]:
    return [
        text
        for text in [document.body, document.consequence, document.remedy]
        if text and any(token in text.lower() for token in tokens)
    ][:2]


def _facets(documents: list[NormalizedDocument]) -> dict[str, list[FacetBucket]]:
    values = {
        "make": Counter(doc.vehicle.make for doc in documents),
        "year": Counter(str(doc.vehicle.year) for doc in documents),
        "component": Counter(value for doc in documents for value in doc.components),
    }
    return {
        name: [FacetBucket(value=value, count=count) for value, count in counts.most_common()]
        for name, counts in values.items()
    }
