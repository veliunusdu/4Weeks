from decimal import Decimal
from pathlib import Path

from app.scrapers.static_source import parse_static_source


def test_parse_static_source_extracts_laptop_offers():
    html = Path("fixtures/static_source.html").read_text(encoding="utf-8")

    offers = parse_static_source(html)

    assert len(offers) == 2

    first = offers[0]

    assert first.source == "static_source"
    assert first.title == "Lenovo IdeaPad 5"
    assert first.brand == "Lenovo"
    assert first.category == "laptop"
    assert first.price == Decimal("24999.90")
    assert first.currency == "TRY"
    assert first.availability == "in_stock"
    assert str(first.url).startswith("https://example.com/laptops/lenovo-ideapad-5")