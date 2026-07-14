from src.data_intelligence_demo.synthetic_pipeline import (
    classify_description,
    hs_chapter,
    normalize_description,
    process_rows,
)


def test_normalize_description():
    assert normalize_description("  Cotton   Knitted Shirt  ") == "cotton knitted shirt"


def test_hs_chapter_extracts_first_two_digits():
    assert hs_chapter("6109.1000") == "61"
    assert hs_chapter("52.05") == "52"


def test_classifies_shirt_with_chapter_context():
    result = classify_description("cotton knitted shirt for men", "6109.1000")
    assert result["category_l1"] == "Apparel"
    assert result["category_l2"] == "Shirts"
    assert result["status"] == "classified"


def test_classifies_yarn_with_chapter_context():
    result = classify_description("combed cotton yarn", "5205.1200")
    assert result["category_l1"] == "Yarn"
    assert result["category_l2"] == "Cotton Yarn"


def test_unclassified_goes_to_manual_review():
    result = classify_description("unknown industrial sample", "9999.0000")
    assert result["category_l1"] == "Unclassified"
    assert result["category_l2"] == "Manual Review"
    assert result["status"] == "needs_review"


def test_process_rows_enriches_records():
    rows = [
        {
            "shipment_date": "2026-01-12",
            "exporter": "Alpha Textiles",
            "importer": "North Retail",
            "hs_code": "6109.1000",
            "raw_description": "cotton knitted shirt for men",
            "quantity": "1200",
            "unit": "pcs",
            "unit_price_usd": "4.50",
            "value_usd": "5400",
        }
    ]

    enriched = process_rows(rows)

    assert len(enriched) == 1
    assert enriched[0]["category_l1"] == "Apparel"
    assert enriched[0]["status"] == "classified"
