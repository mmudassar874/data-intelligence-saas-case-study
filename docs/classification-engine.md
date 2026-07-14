
# Classification Engine

The product classification engine uses a layered rule-based design.

## Classification order

```text
1. HS-code override rules
2. Keyword and full-text matching
3. Context-aware chapter filtering
4. Manual review package
5. Final fallback category
```

## Why layered classification?

Shipment descriptions are noisy. A single keyword engine can misclassify products when the same word means different things in different HS-code chapters.

The safer approach is to combine:

* HS-code context
* product taxonomy
* keyword priority
* PostgreSQL full-text search
* review packages
* dictionary update workflow

## Review package concept

When rows cannot be classified, the system creates a review package with:

* raw description
* normalized description
* suggested new keywords
* row identifiers
* review summary

This allows a human reviewer to improve the rulebook rather than silently hiding failures.
