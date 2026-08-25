# Fixtures

Do not commit a fixture until its origin, license or permission basis, checksum, and transformations are recorded here.

Prefer small synthetic fixtures for blocked responses, rate limits, malformed HTML, encoding problems, pagination, duplicate records, and scanned-document OCR cases.

## `backend/tests/fixtures/nhtsa_recalls.json`

- Origin: synthetic data shaped like the public NHTSA recalls API response
- License: project-authored synthetic fixture; MIT project license applies
- Purpose: Milestone 1 model and normalization exercises
- Transformation: names and recall details are invented; field names mirror the planned adapter contract
