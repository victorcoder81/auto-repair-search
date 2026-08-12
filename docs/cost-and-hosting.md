# Cost and hosting

## Local

The target local cost is zero. Python, React, PostgreSQL, OpenSearch, Airflow, PyMuPDF, and Tesseract are open-source. Daily development keeps Airflow off and caps OpenSearch heap at 512 MB.

## Optional online hosting

A small Linux VPS can host Caddy, the React build, FastAPI, PostgreSQL, and a tightly constrained single-node OpenSearch demo. Four GB RAM is a practical minimum; eight GB is more comfortable. OpenSearch, PostgreSQL, and Airflow must not be publicly exposed.

Expected envelope: roughly EUR 5-15 per month for a small VPS, depending on provider and region. A custom domain is optional and typically adds a small annual cost. Verify current prices before purchase.

Airflow does not need to run continuously for a learning deployment. Seeded data keeps search stable while ingestion runs manually or on a short schedule.

## AWS

Managed OpenSearch provides useful production experience but is poor value early in the learning path. AWS bills instance or serverless compute, storage, and transfer separately. Use the local/VPS deployment first, then temporarily deploy AWS only when the learning value justifies the bill.

Set billing alerts and explicit resource deletion steps before any paid cloud experiment.
