# System walkthrough

Use this walkthrough after each major milestone to verify the system and practice explaining how its components work together.

1. State the ingestion/search problem and show the architecture (30 seconds).
2. Trigger a deterministic import containing an API response, HTML page, and scanned PDF.
3. Show the pipeline stages and one malformed record isolated without failing the run.
4. Open a normalized record and trace it to immutable raw evidence.
5. Search a phrase such as `2019 Civic brake vibration`.
6. Filter by vehicle, document type, and year; point out facets and highlights.
7. Explain one relevance decision using the mapping and query.
8. Show classifier confidence and evaluation metrics.
9. Compare the measured limits with the documented AWS/Kubernetes/Spark evolution.

Keep a pre-seeded dataset available. Live ingestion illustrates behavior but should not be required to complete the walkthrough.
