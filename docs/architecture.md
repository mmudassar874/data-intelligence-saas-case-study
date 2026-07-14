# Data Intelligence SaaS Case Study

A public-safe case study of a solo-founder analytics platform for shipment and trade intelligence.

This repository does **not** contain production source code, private data, credentials, customer records, database dumps, API keys, or proprietary business assets. It is a sanitized engineering case study that explains the architecture, data pipeline, classification workflow, embedded analytics approach, and observability design behind a private Data Intelligence platform.

## What this case study demonstrates

- SaaS analytics platform architecture
- PostgreSQL analytical modeling
- Airflow-style ETL pipeline design
- Master-data governance workflow
- Product classification engine design
- Superset embedded analytics pattern
- Subscription-gated dashboard access concept
- Dockerized analytics infrastructure
- Monitoring and observability design
- Security and redaction principles

## System overview

The private platform combined:

- Node.js / Express portal
- PostgreSQL-backed user and subscription state
- Passport authentication
- Email verification and password reset flows
- Paddle subscription billing integration
- Apache Superset embedded dashboards
- PostgreSQL analytical warehouse
- Redis-backed sessions and caching
- Dockerized Superset/PostgreSQL/Redis services
- Prometheus, Grafana, Loki, Promtail, cAdvisor, and exporter-based monitoring
- Airflow-style Python DAGs for ingestion, transformation, classification, and governance

## Data pipeline concept

```text
Raw shipment files
        |
        v
Preprocessing and SOP validation
        |
        v
Dimension lookup and master-data mapping
        |
        v
Unmatched importer/exporter governance reports
        |
        v
HS-code and keyword classification
        |
        v
Manual review package generation
        |
        v
Dictionary and keyword update workflow
        |
        v
Final classification
        |
        v
Materialized dashboard views
        |
        v
Embedded Superset dashboards in SaaS portal
````

## Repository structure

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

src/data_intelligence_demo/
  synthetic_pipeline.py

tests/
  test_synthetic_pipeline.py
```

## Why this is public-safe

The original implementation is private. This repository uses:

* synthetic rows
* simplified schemas
* generic table names
* no secrets
* no real company records
* no customer data
* no production domains
* no production IP addresses
* no database dumps
* no private API configuration

## Engineering focus

This project is intended to show the engineering thinking behind the platform:

* data modeling
* ETL design
* rule-based classification
* governance workflow
* analytical materialization
* embedded BI architecture
* secure public redaction
  '@ | Set-Content -Encoding UTF8 README.md

@'

# Architecture

This case study represents a sanitized version of a private SaaS analytics platform.

## High-level components

```text
User Browser
    |
    v
SaaS Portal
    |
    |-- Authentication
    |-- Subscription status
    |-- Dashboard access checks
    |
    v
Embedded Analytics Layer
    |
    v
Superset
    |
    |-- Metadata database
    |-- Redis cache
    |-- Guest-token dashboard access
    |
    v
Analytical PostgreSQL Database
    |
    |-- Fact tables
    |-- Dimension tables
    |-- Materialized views
    |-- Trigger-based enrichment
    |-- Classification logic
```

## Main responsibilities

### Portal

The portal controls account access, authentication, subscription state, and dashboard access.

### Analytical database

The analytical database stores cleaned shipment facts, dimensions, classification outputs, and dashboard-ready materialized views.

### Pipeline layer

The pipeline layer performs ingestion, cleaning, validation, classification, governance reporting, and materialized-view refreshes.

### Embedded analytics

Superset dashboards are embedded behind application-level access checks.

### Observability

Monitoring is designed around service health, database metrics, container metrics, logs, and dashboard infrastructure visibility.
