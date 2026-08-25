# Milestone 1: Models and normalization

## What you are learning

External data is untrusted and source-specific. Search, APIs, and classifiers should not each
learn the quirks of every source. This milestone creates an anti-corruption boundary:

```text
NHTSA-shaped dictionary -> normalization function -> trusted Pydantic model
```

You will practice Python type annotations, nested models, validation constraints, field
normalization, pure functions, date parsing, and test-driven development.

## Your task

Complete `models.py` and `normalize_nhtsa_recall()` without changing the supplied tests.

### SourceMetadata

- `adapter`: non-empty string
- `source_url`: validated HTTP URL
- `retrieved_at`: timezone-aware datetime
- `content_sha256`: exactly 64 lowercase hexadecimal characters
- `raw_artifact_uri`: non-empty string

### Vehicle

- `year`: integer between 1886 and 2100
- `make` and `model`: non-empty strings with surrounding whitespace removed

### ExtractionMetadata

- `method`: one of `api`, `html`, `pdf_text`, or `ocr`
- `ocr_used`: boolean
- `quality_score`: float from 0.0 through 1.0

### NormalizedDocument

- `schema_version`: the literal value `"1"`
- `document_id`: non-empty string
- `source`: `SourceMetadata`
- `document_type`: currently the literal value `"recall"`
- `title` and `body`: non-empty strings
- `vehicle`: `Vehicle`
- `components`: non-empty list of strings
- `published_at`: date
- `extraction`: `ExtractionMetadata`

### Normalization rules

- Build the document ID as `nhtsa-recall:<NHTSACampaignNumber>`.
- Convert `ModelYear` from a source string to an integer.
- Display `Make`, `Model`, and `Component` in title case in the title.
- Preserve the source component value in the `components` list.
- Parse `ReportReceivedDate`, which is formatted as `MM/DD/YYYY`.
- Treat an API record as extraction method `api`, with no OCR and quality `1.0`.
- Do not mutate the input dictionary.
- Do not perform I/O in the normalization function.

## Working method

1. Run `pytest` and read the first failure.
2. Implement only enough to address that failure.
3. Run the tests again and repeat.
4. Run `ruff check .` after the tests pass.

Ask for **Hint 1** when you want conceptual direction, **Hint 2** for pseudocode, or
**Hint 3** for a focused code example.

## Completion check

- All supplied tests pass.
- `ruff check .` passes.
- You can explain why validation belongs at the normalization boundary.
- You can explain why `normalize_nhtsa_recall()` is a pure function.
