"""OpenSearch implementation of the search contract.

Imported only when SEARCH_BACKEND=opensearch so offline development stays light.
"""

from time import perf_counter
from typing import Any

from auto_repair_search.models import (
    FacetBucket,
    NormalizedDocument,
    SearchFilters,
    SearchHit,
    SearchResponse,
)
from auto_repair_search.search import SearchRepository

INDEX_NAME = "repair-docs-v1"
READ_ALIAS = "repair-docs"


class OpenSearchRepository(SearchRepository):
    def __init__(self, url: str) -> None:
        from opensearchpy import OpenSearch

        self.client = OpenSearch(hosts=[url], use_ssl=url.startswith("https"), verify_certs=False)
        self._ensure_index()

    def _ensure_index(self) -> None:
        if self.client.indices.exists(index=INDEX_NAME):
            return
        self.client.indices.create(
            index=INDEX_NAME,
            body={
                "settings": {"index": {"number_of_shards": 1, "number_of_replicas": 0}},
                "mappings": {
                    "properties": {
                        "title": {"type": "text"},
                        "body": {"type": "text"},
                        "consequence": {"type": "text"},
                        "remedy": {"type": "text"},
                        "vehicle": {
                            "properties": {
                                "make": {"type": "keyword"},
                                "model": {"type": "keyword"},
                                "year": {"type": "integer"},
                            }
                        },
                        "components": {"type": "keyword"},
                        "published_at": {"type": "date"},
                    }
                },
                "aliases": {READ_ALIAS: {}},
            },
        )

    def replace_all(self, documents: list[NormalizedDocument]) -> None:
        from opensearchpy.helpers import bulk

        self.client.delete_by_query(
            index=INDEX_NAME, body={"query": {"match_all": {}}}, refresh=True
        )
        actions = [
            {"_index": INDEX_NAME, "_id": doc.document_id, "_source": doc.model_dump(mode="json")}
            for doc in documents
        ]
        if actions:
            bulk(self.client, actions, refresh=True)

    def get(self, document_id: str) -> NormalizedDocument | None:
        try:
            result = self.client.get(index=READ_ALIAS, id=document_id)
        except Exception as exc:
            if getattr(exc, "status_code", None) == 404:
                return None
            raise
        return NormalizedDocument.model_validate(result["_source"])

    def count(self) -> int:
        return int(self.client.count(index=READ_ALIAS)["count"])

    def search(self, query: str, filters: SearchFilters) -> SearchResponse:
        started = perf_counter()
        clauses: list[dict[str, Any]] = []
        for field, value in [
            ("vehicle.make", filters.make),
            ("vehicle.model", filters.model),
            ("vehicle.year", filters.year),
            ("components", filters.component),
        ]:
            if value is not None:
                clauses.append({"term": {field: value}})
        text_query: dict[str, Any] = {"match_all": {}}
        if query:
            text_query = {
                "multi_match": {
                    "query": query,
                    "fields": ["title^4", "body", "consequence", "remedy"],
                }
            }
        body = {
            "size": 50,
            "query": {"bool": {"must": [text_query], "filter": clauses}},
            "highlight": {
                "pre_tags": [""],
                "post_tags": [""],
                "fields": {"body": {}, "consequence": {}, "remedy": {}},
            },
            "aggs": {
                "make": {"terms": {"field": "vehicle.make"}},
                "year": {"terms": {"field": "vehicle.year"}},
                "component": {"terms": {"field": "components"}},
            },
        }
        result = self.client.search(index=READ_ALIAS, body=body)
        hits = [
            SearchHit(
                document=NormalizedDocument.model_validate(hit["_source"]),
                score=hit.get("_score") or 1.0,
                highlights=[
                    value for group in hit.get("highlight", {}).values() for value in group
                ],
            )
            for hit in result["hits"]["hits"]
        ]
        facets = {
            name: [
                FacetBucket(value=str(bucket["key"]), count=bucket["doc_count"])
                for bucket in aggregation["buckets"]
            ]
            for name, aggregation in result["aggregations"].items()
        }
        return SearchResponse(
            query=query,
            total=result["hits"]["total"]["value"],
            took_ms=max(result["took"], round((perf_counter() - started) * 1000)),
            hits=hits,
            facets=facets,
        )
