# Architecture

## Working system

```text
NHTSA API      HTML fixtures      Public PDFs
    |               |                  |
API adapter      Scrapy            PDF loader
    \               |                  /
             raw artifact store
                     |
       extraction and normalization
                     |
        classification and validation
                     |
       repair-docs-v1 -> read alias
                OpenSearch
                     |
                  FastAPI
                     |
             React operations UI
```

Airflow will orchestrate `discover -> fetch -> extract/OCR -> normalize -> classify -> bulk index -> quality report`. It is intentionally optional locally.

## Component boundaries

- Adapters acquire bytes and source metadata. They do not shape search documents.
- The raw store is append-only and addressed by content hash.
- Extractors turn bytes into text and extraction metadata.
- Normalizers produce the shared Pydantic contract.
- Classifiers add versioned labels and confidence without overwriting source facts.
- Indexers own mappings, aliases, bulk writes, and reindexing.
- FastAPI exposes read-oriented search and provenance endpoints.
- React provides search, filters, facets, highlights, evidence, and pipeline status.

## Local profiles

The daily profile runs the backend and frontend natively plus OpenSearch and PostgreSQL in Docker. OpenSearch uses a 512 MB JVM heap and a single node. Airflow and OCR are started only when working on those features. The target dataset is 500-5,000 records and 20-50 PDFs.

## Production evolution

Raw files move to S3, discovery/fetch work moves through SQS or Kafka, stateless workers run on Kubernetes, large batch normalization moves to Spark on EMR, and search moves to managed OpenSearch. This is a design target, not an implementation claim.
