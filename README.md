# Data Intelligence SaaS Case Study

[![Tests](https://github.com/mmudassar874/data-intelligence-saas-case-study/actions/workflows/tests.yml/badge.svg)](https://github.com/mmudassar874/data-intelligence-saas-case-study/actions/workflows/tests.yml)

A public-safe engineering case study of a private SaaS analytics platform for shipment and trade intelligence.

This repository does not expose production source code, credentials, customer data, database dumps, dashboard IDs, private domains, IP addresses, or proprietary business datasets. Instead, it presents the architecture, data pipeline design, access-control model, and simplified synthetic demos behind a private Data Intelligence platform.

---

## Executive Summary

The private Data Intelligence platform was built as a full-stack SaaS analytics system combining:

- Node.js / Express-style customer portal logic
- PostgreSQL-backed user, subscription, and analytics data
- Passport authentication patterns
- Paddle-style subscription billing flow
- Apache Superset embedded analytics
- Redis-backed sessions and caching concepts
- PostgreSQL analytical warehouse design
- Airflow-style Python data pipelines
- Master-data governance workflows
- Rule-based product classification
- Materialized dashboard views
- Prometheus / Grafana / Loki / Promtail observability design

This public repository is a sanitized case study showing the engineering approach without leaking private implementation details.

---

## Why This Project Matters

Many analytics projects stop at dashboards. This system went further.

It connected the full chain:

```text
raw shipment data
    -> cleaning and validation
    -> master-data mapping
    -> product classification
    -> governance review
    -> analytical materialization
    -> subscription-gated portal access
    -> embedded business dashboards
````

The goal was not only to display data, but to create a repeatable data product where every failed classification, unmatched company, or missing dictionary entry becomes a governance task that improves the next pipeline run.

---

## Public-Safe Architecture

```text
+-----------------------+
| SaaS Portal            |
| Node.js / Express      |
| Auth + Plans + Access  |
+-----------+-----------+
            |
            v
+-----------------------+
| Embedded Analytics     |
| Superset Guest Access  |
| Dashboard Access Gate  |
+-----------+-----------+
            |
            v
+-----------------------+
| Analytical PostgreSQL  |
| Facts, Dimensions,     |
| Materialized Views     |
+-----------+-----------+
            |
            v
+-----------------------+
| Pipeline Layer         |
| Python / Airflow-style |
| ETL + Classification   |
+-----------+-----------+
            |
            v
+-----------------------+
| Observability Layer    |
| Prometheus, Grafana,   |
| Loki, Promtail         |
+-----------------------+
```

---

## Repository Contents

```text
docs/
  architecture.md
  data-pipeline.md
  classification-engine.md
  master-data-governance.md
  embedded-analytics.md
  observability.md
  security-and-redaction.md

sql/
  sanitized_schema_example.sql
  sanitized_materialized_views.sql

examples/
  sample_raw_shipments.csv
  sample_classification_review.csv
  sample_dashboard_summary.csv

src/
  data_intelligence_demo/
    synthetic_pipeline.py

  portal_access_demo/
    portalAccess.js

tests/
  test_synthetic_pipeline.py

tests-js/
  portalAccess.test.js
```

---

## Tech Stack Represented

| Layer          | Technologies / Concepts                                    |
| -------------- | ---------------------------------------------------------- |
| Portal         | Node.js, Express-style routing, access-control logic       |
| Authentication | Passport-style authentication, session-aware access checks |
| Billing        | Subscription-gated access model                            |
| Embedded BI    | Apache Superset-style dashboard embedding                  |
| Database       | PostgreSQL analytical modeling                             |
| Caching        | Redis-style session/cache design                           |
| Data Pipeline  | Python, Airflow-style DAG workflow                         |
| Classification | HS-code rules, keyword matching, chapter-aware logic       |
| Governance     | Master-data review packages and dictionary updates         |
| Observability  | Prometheus, Grafana, Loki, Promtail, exporters             |
| CI             | GitHub Actions for Python and JavaScript tests             |

---

## Data Pipeline Design

The private system followed a multi-stage data workflow:

```text
1. Raw file ingestion
2. Column normalization
3. SOP validation and filtering
4. Dimension lookup
5. Importer/exporter governance reporting
6. HS-code classification
7. Keyword-based product classification
8. Manual review package generation
9. Dictionary and keyword update workflow
10. Final classification fallback
11. Dashboard materialized-view refresh
```

This public repo includes a simplified synthetic Python implementation of the classification idea.

Run locally:

```bash
python -m pytest -q
```

---

## JavaScript Portal Access Demo

The private platform used a portal layer to control dashboard access based on authentication and subscription state.

This repo includes a public-safe JavaScript demo showing the simplified access-control concept:

```text
user request
    -> authentication check
    -> subscription status check
    -> plan-to-dashboard resolution
    -> public-safe guest-token payload structure
    -> dashboard access response
```

Run locally:

```bash
node --test tests-js/portalAccess.test.js
```

The JavaScript demo intentionally avoids real domains, secrets, dashboard UUIDs, payment provider logic, Superset credentials, and database access.

---

## Classification Engine Concept

The classification design uses layered rules:

```text
HS-code context
    -> keyword match
    -> priority ranking
    -> chapter-aware filtering
    -> manual review fallback
```

This avoids blindly classifying noisy product descriptions and creates an improvement loop through review packages and dictionary updates.

---

## Master-Data Governance

The platform design includes governance workflows for:

* importers
* exporters
* HS codes
* units
* product taxonomy
* keyword rules
* fabric/fiber enrichment concepts
* dashboard-ready dimensions

The key idea: unknown or unmatched values are not silently ignored. They become review outputs that improve the system.

---

## Embedded Analytics Pattern

The private platform used an embedded dashboard architecture conceptually similar to:

```text
authenticated user
    -> subscription check
    -> allowed dashboard resolution
    -> short-lived dashboard access payload
    -> embedded analytics view
```

This repository includes only a simplified public-safe access model.

---

## Observability Design

The private infrastructure included monitoring and log-collection concepts around:

* application health
* PostgreSQL metrics
* Redis/cache behavior
* container metrics
* host metrics
* Nginx/application logs
* dashboard infrastructure visibility

The public documentation describes the monitoring architecture without exposing production configuration.

---

## Security and Redaction

This repository intentionally excludes:

* `.env` files
* API keys
* JWT secrets
* OAuth secrets
* SMTP credentials
* payment provider credentials
* production Docker Compose files
* database dumps
* private dashboards
* real customer or company records
* production domains
* production IP addresses
* proprietary datasets

The private repos remain private. This public repo explains the engineering without exposing the system.

---

## Tests

This repository includes both Python and JavaScript tests.

```bash
python -m pytest -q
node --test tests-js/portalAccess.test.js
```

GitHub Actions runs both test suites automatically.

---

## What This Demonstrates to Recruiters / Reviewers

This project demonstrates practical engineering across:

* full-stack SaaS architecture
* data engineering
* analytics platform design
* PostgreSQL modeling
* rule-based classification
* master-data governance
* embedded BI architecture
* access-control thinking
* observability planning
* secure public redaction

It is designed as a portfolio-safe representation of private production-style engineering work.
