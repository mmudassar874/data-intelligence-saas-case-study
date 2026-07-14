
# Master Data Governance

The platform uses master-data governance to keep importer, exporter, HS-code, unit, and product-taxonomy data consistent.

## Governed entities

* Importers
* Exporters
* HS codes
* Units
* Product taxonomy
* Keyword rules
* Fabric construction
* Gender and dye-status enrichment

## Governance cycle

```text
Unknown value detected
        |
        v
Unmatched report generated
        |
        v
Human review
        |
        v
Dictionary update template
        |
        v
Validated database update
        |
        v
Future pipeline runs improve automatically
```

## Entity resolution

The private workflow included entity-resolution concepts for grouping similar company names into canonical names. This public repo does not include real company names or matching assets.
