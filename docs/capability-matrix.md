# Capability matrix

This matrix turns each target technology into a practical exercise and a verifiable learning outcome. Change a row to `Completed` only when the implementation and verification exist.

| Capability | Practical exercise and outcome | Status |
| --- | --- | --- |
| Python crawling patterns | Scrapy adapter, retries, throttling, dedupe, controlled failure fixtures | Planned |
| Web pages, APIs, PDFs, OCR | NHTSA adapter, fixture crawler, PyMuPDF, Tesseract fallback | Planned |
| Unify heterogeneous documents | Versioned Pydantic data contract and contract tests | Planned |
| Preprocess for ML/NLP/search | Normalization, enrichment, quality checks, classifier input | Planned |
| Elasticsearch/OpenSearch | Explicit mapping, analyzers, bulk indexing, aliases, relevance tests | Planned |
| REST APIs | FastAPI search, facets, evidence, health, and pipeline endpoints | Planned |
| React | Search operations UI and pipeline status view | Planned |
| Airflow | Idempotent end-to-end DAG with retries and backfill discussion | Planned |
| Kubernetes and AWS | Build tested container images and document an EKS/S3/SQS/OpenSearch evolution | Planned |
| Spark/EMR | Scaling design and a local data-shaping contract compatible with batch execution | Planned |
| Classification / NLP | Local baseline classifier, model version, confidence, and metrics | Planned |
| Adversarial environment | Ethical failure simulations: rate limits, malformed responses, blocks; no bypassing controls | Planned |
| Scaling analysis | Produce load-test results, bottleneck analysis, partitioning options, and a cost model | Planned |

## Communication principle

Keep implemented behavior, measured results, and architectural hypotheses separate. This makes it easier to see what you have practiced directly and what still needs an experiment.
