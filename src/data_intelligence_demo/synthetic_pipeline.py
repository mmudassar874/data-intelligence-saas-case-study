"""Synthetic public-safe pipeline demo for the Data Intelligence SaaS case study."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class KeywordRule:
    keyword: str
    category_l1: str
    category_l2: str
    priority: int = 1
    chapter_context: str | None = None


DEFAULT_RULES: tuple[KeywordRule, ...] = (
    KeywordRule("shirt", "Apparel", "Shirts", priority=10, chapter_context="61"),
    KeywordRule("trouser", "Apparel", "Trousers", priority=10, chapter_context="62"),
    KeywordRule("denim", "Apparel", "Trousers", priority=8, chapter_context="62"),
    KeywordRule("bed linen", "Home Textile", "Bed Linen", priority=10, chapter_context="63"),
    KeywordRule("yarn", "Yarn", "Cotton Yarn", priority=10, chapter_context="52"),
    KeywordRule("cotton", "Textile", "Cotton Products", priority=3),
)


def normalize_description(text: str) -> str:
    """Return a lowercase, whitespace-normalized description."""
    return " ".join(str(text or "").lower().strip().split())


def hs_chapter(hs_code: str) -> str:
    """Return the first two digits of an HS code."""
    digits = "".join(ch for ch in str(hs_code) if ch.isdigit())
    return digits[:2]


def classify_description(
    raw_description: str,
    hs_code: str,
    rules: Iterable[KeywordRule] = DEFAULT_RULES,
) -> dict[str, str]:
    """Classify a shipment description using chapter-aware keyword rules."""
    normalized = normalize_description(raw_description)
    chapter = hs_chapter(hs_code)

    candidates: list[KeywordRule] = []
    for rule in rules:
        chapter_ok = rule.chapter_context is None or rule.chapter_context == chapter
        if chapter_ok and rule.keyword in normalized:
            candidates.append(rule)

    if not candidates:
        return {
            "category_l1": "Unclassified",
            "category_l2": "Manual Review",
            "status": "needs_review",
        }

    best = sorted(candidates, key=lambda r: r.priority, reverse=True)[0]
    return {
        "category_l1": best.category_l1,
        "category_l2": best.category_l2,
        "status": "classified",
    }


def process_rows(rows: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    """Classify raw shipment rows and return enriched rows."""
    enriched: list[dict[str, str]] = []

    for row in rows:
        result = classify_description(
            raw_description=row.get("raw_description", ""),
            hs_code=row.get("hs_code", ""),
        )
        enriched.append({**row, **result})

    return enriched


def read_csv(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path: str | Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return

    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    input_path = Path("examples/sample_raw_shipments.csv")
    output_path = Path("examples/generated_classified_shipments.csv")

    rows = read_csv(input_path)
    enriched = process_rows(rows)
    write_csv(output_path, enriched)

    print(f"Processed {len(enriched)} synthetic shipments.")
    print(f"Output written to {output_path}")


if __name__ == "__main__":
    main()
