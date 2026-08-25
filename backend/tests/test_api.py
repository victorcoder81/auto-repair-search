import pytest

pytest.importorskip("fastapi")

from fastapi.testclient import TestClient  # noqa: E402

from auto_repair_search.app import app


def test_search_returns_seeded_recall() -> None:
    with TestClient(app) as client:
        response = client.get("/api/search", params={"q": "brake hose", "make": "Honda"})

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["hits"][0]["document"]["document_id"] == "nhtsa-recall:24V001000"


def test_document_exposes_provenance() -> None:
    with TestClient(app) as client:
        response = client.get("/api/documents/nhtsa-recall:24V001000")

    assert response.status_code == 200
    assert response.json()["source"]["raw_artifact_uri"].startswith("raw://sha256/")
