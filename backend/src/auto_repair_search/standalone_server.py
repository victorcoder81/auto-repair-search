"""Dependency-free development server for constrained Windows environments."""

import json
import mimetypes
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from auto_repair_search.ingestion import IngestionService
from auto_repair_search.models import SearchFilters
from auto_repair_search.raw_store import FileRawStore
from auto_repair_search.sample_data import SAMPLE_NHTSA_PAYLOAD
from auto_repair_search.search import MemorySearchRepository, SearchRepository

FRONTEND_DIST = Path(__file__).resolve().parents[3] / "frontend" / "dist"


def build_search_repository() -> tuple[str, SearchRepository]:
    backend = os.getenv("SEARCH_BACKEND", "memory").lower()
    if backend == "opensearch":
        from auto_repair_search.opensearch_repository import OpenSearchRepository

        return backend, OpenSearchRepository(os.getenv("OPENSEARCH_URL", "http://localhost:9200"))
    return "memory", MemorySearchRepository()


search_backend, search_repository = build_search_repository()
ingestion_service = IngestionService(FileRawStore(Path("data/raw")), search_repository)


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self.send_json(
                {
                    "status": "ok",
                    "search_backend": search_backend,
                    "documents": search_repository.count(),
                }
            )
            return
        if parsed.path == "/api/search":
            values = parse_qs(parsed.query)
            year_value = _first(values, "year")
            result = search_repository.search(
                _first(values, "q") or "",
                SearchFilters(
                    make=_first(values, "make"),
                    model=_first(values, "model"),
                    year=int(year_value) if year_value else None,
                    component=_first(values, "component"),
                ),
            )
            self.send_json(result.model_dump(mode="json"))
            return
        if parsed.path.startswith("/api/documents/"):
            document_id = unquote(parsed.path.removeprefix("/api/documents/"))
            document = search_repository.get(document_id)
            if document is None:
                self.send_json({"detail": "Document not found"}, HTTPStatus.NOT_FOUND)
            else:
                self.send_json(document.model_dump(mode="json"))
            return
        if parsed.path == "/api/ingestion/latest":
            report = ingestion_service.last_report
            self.send_json(report.model_dump(mode="json") if report else None)
            return
        self.serve_static(parsed.path)

    def do_POST(self) -> None:  # noqa: N802
        if urlparse(self.path).path != "/api/ingestion/seed":
            self.send_json({"detail": "Not found"}, HTTPStatus.NOT_FOUND)
            return
        report = seed()
        self.send_json(report.model_dump(mode="json"))

    def send_json(self, value: object, status: HTTPStatus = HTTPStatus.OK) -> None:
        payload = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def serve_static(self, url_path: str) -> None:
        requested = FRONTEND_DIST / url_path.lstrip("/")
        path = requested if requested.is_file() else FRONTEND_DIST / "index.html"
        if not path.is_file():
            self.send_error(HTTPStatus.SERVICE_UNAVAILABLE, "Build the frontend first")
            return
        payload = path.read_bytes()
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args: object) -> None:
        print(f"[web] {format % args}")


def _first(values: dict[str, list[str]], key: str) -> str | None:
    options = values.get(key)
    return options[0] if options else None


def seed():
    return ingestion_service.ingest_nhtsa_payload(
        SAMPLE_NHTSA_PAYLOAD,
        "https://api.nhtsa.gov/recalls/recallsByVehicle",
    )


def main() -> None:
    seed()
    port = int(os.getenv("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), RequestHandler)
    print(f"Auto Repair Search running at http://127.0.0.1:{port} with {search_backend}")
    server.serve_forever()


if __name__ == "__main__":
    main()
