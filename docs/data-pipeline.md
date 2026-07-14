
# Data Pipeline

The private platform used an Airflow-style pipeline design. This public case study describes the workflow without exposing production code or data.

## Pipeline stages

1. **Raw file ingestion**

   Shipment files are collected from controlled input folders.

2. **Preprocessing**

   Raw columns are normalized into a stable schema. Date, quantity, unit price, currency, value, exporter, importer, HS code, and description fields are cleaned.

3. **SOP validation**

   Rows are checked against basic data-quality rules. Some records are flagged for review, while clearly irrelevant rows are excluded.

4. **Dimension mapping**

   Cleaned values are mapped against master dictionaries:

   * exporters
   * importers
   * HS codes
   * units
   * product taxonomy
   * fabric construction

5. **Governance reporting**

   Unmatched values are exported into review packages so master dictionaries can be improved over time.

6. **Classification**

   Product classification combines HS-code logic, keyword logic, full-text search, and manual-review fallback.

7. **Materialization**

   Dashboard-ready views are refreshed for fast analytical queries.

## Design goal

The core idea is to make the system improve with each data cycle. Unknown values become governance tasks, governance updates improve dictionaries, and improved dictionaries increase future classification coverage.
