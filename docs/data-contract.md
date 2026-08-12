# Data contract

The normalized record will be versioned and must retain enough provenance to reproduce every derived field.

## Initial shape

```json
{
  "schema_version": "1",
  "document_id": "stable-source-derived-id",
  "source": {
    "adapter": "nhtsa_recalls",
    "source_url": "https://example.invalid/record",
    "retrieved_at": "2026-08-13T12:00:00Z",
    "content_sha256": "...",
    "raw_artifact_uri": "raw://sha256/..."
  },
  "document_type": "recall",
  "title": "...",
  "body": "...",
  "vehicle": {
    "make": "Honda",
    "model": "Civic",
    "year": 2019
  },
  "components": ["service brakes"],
  "published_at": "2019-01-01",
  "extraction": {
    "method": "api",
    "ocr_used": false,
    "quality_score": 1.0
  },
  "classification": {
    "label": "braking",
    "confidence": 0.93,
    "model_version": "baseline-v1"
  }
}
```

## Invariants

- `document_id` is stable across safe reruns.
- Raw bytes are immutable and addressed by checksum.
- Source facts and model-derived fields remain distinguishable.
- Every schema change is versioned and covered by adapter contract tests.
- Missing information is represented as missing, not guessed.
