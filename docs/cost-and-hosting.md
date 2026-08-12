# Cost and hosting

## Local

The target local cost is zero. Python, React, PostgreSQL, OpenSearch, Airflow, PyMuPDF, and Tesseract are open-source. Daily development keeps Airflow off and caps OpenSearch heap at 512 MB.

## Portfolio hosting

A small Linux VPS can host Caddy, the React build, FastAPI, PostgreSQL, and a tightly constrained single-node OpenSearch demo. Four GB RAM is a practical minimum; eight GB is more comfortable. OpenSearch, PostgreSQL, and Airflow must not be publicly exposed.

Expected envelope: roughly EUR 5-15 per month for a small VPS, depending on provider and region. A custom domain is optional and typically adds a small annual cost. Verify current prices before purchase.

Airflow does not need to run continuously for a portfolio demo. Seeded data keeps the public search stable while ingestion runs manually or on a short schedule.

## AWS

Managed OpenSearch gives credible production features but is poor value for an early portfolio demo. AWS bills instance or serverless compute, storage, and transfer separately. Use the local/VPS deployment first, then document or temporarily deploy AWS only when the learning value justifies the bill.

Set billing alerts and explicit resource deletion steps before any paid cloud experiment.
