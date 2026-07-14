
# Embedded Analytics

The private platform embedded Superset dashboards inside a SaaS portal.

## Access pattern

```text
Authenticated user
        |
        v
Portal checks subscription state
        |
        v
Portal resolves allowed dashboard
        |
        v
Portal requests short-lived dashboard token
        |
        v
Frontend embeds Superset dashboard
```

## Public-safe description

This case study demonstrates the concept of subscription-gated dashboard embedding. It does not expose production dashboard IDs, tokens, domains, secrets, or Superset role configuration.

## Key ideas

* Application controls access.
* Analytics layer renders dashboards.
* Backend issues only short-lived access material.
* Dashboard access is tied to plan/subscription state.
  '@ | Set-Content -Encoding UTF8 docs\embedded-analytics.md

@'

# Observability

The private infrastructure used a monitoring-oriented deployment design.

## Observability components

* Prometheus for metrics collection
* Grafana for dashboards and alerts
* Loki for log storage
* Promtail for log shipping
* Node Exporter for host metrics
* cAdvisor for container metrics
* PostgreSQL exporter for database metrics
* Redis exporter for cache metrics

## Monitoring goals

* Detect service failures
* Track container and host resource usage
* Observe database health
* Monitor Redis/cache behavior
* Collect portal, Nginx, and container logs
* Support operational troubleshooting
  '@ | Set-Content -Encoding UTF8 docs\observability.md

@'

# Security and Redaction

The original platform repositories are private. This public case study is intentionally sanitized.

## Redaction rules

This repository must never contain:

* `.env` files
* private credentials
* API keys
* JWT secrets
* SMTP passwords
* OAuth secrets
* payment provider secrets
* database dumps
* real company names
* customer records
* production domains
* VPS IP addresses
* private dashboard IDs
* production Docker Compose files
* proprietary business datasets

## Public-safe substitutes

The public repo uses:

* synthetic CSV examples
* simplified SQL schema
* generic role names
* fake company names
* safe dashboard concepts
* sanitized pipeline logic
* unit-tested toy pipeline

## Security principle

Private repos remain private. Public repos explain the engineering without leaking the system.
