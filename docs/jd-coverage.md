# Job-description coverage

This matrix distinguishes working evidence from planned evidence. Change a row to `Implemented` only when the linked code and verification exist.

| Requirement | Planned evidence | Status |
| --- | --- | --- |
| Python crawling at scale | Scrapy adapter, retries, throttling, dedupe, controlled failure fixtures | Planned |
| Web pages, APIs, PDFs, OCR | NHTSA adapter, fixture crawler, PyMuPDF, Tesseract fallback | Planned |
| Unify heterogeneous documents | Versioned Pydantic data contract and contract tests | Planned |
| Preprocess for ML/NLP/search | Normalization, enrichment, quality checks, classifier input | Planned |
| Elasticsearch/OpenSearch | Explicit mapping, analyzers, bulk indexing, aliases, relevance tests | Planned |
| REST APIs | FastAPI search, facets, evidence, health, and pipeline endpoints | Planned |
| React | Search operations UI and pipeline status view | Planned |
| Airflow | Idempotent end-to-end DAG with retries and backfill discussion | Planned |
| Kubernetes and AWS | Tested container images plus a documented EKS/S3/SQS/OpenSearch evolution | Planned |
| Spark/EMR | Scaling design and a local data-shaping contract compatible with batch execution | Planned |
| Classification / NLP | Local baseline classifier, model version, confidence, and metrics | Planned |
| Adversarial environment | Ethical failure simulations: rate limits, malformed responses, blocks; no bypassing controls | Planned |
| High-scale production thinking | Load-test results, bottleneck analysis, partitioning and cost model | Planned |

## Interview rule

Describe what is implemented, what was measured, and what is architectural reasoning as three separate categories. That distinction is evidence of senior judgment.
