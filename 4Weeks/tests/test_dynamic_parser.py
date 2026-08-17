from decimal import Decimal
from pathlib import Path

import pytest

from app.scrapers.dynamic_source import parse_dynamic_source


@pytest.mark.asyncio
async def test_parse_dynamic_source_extracts_javascript_rendered_offers():
    fixture_path = Path("fixtures/dynamic_source.html").resolve()

    offers = await parse_dynamic_source(fixture_path.as_uri())

    assert len(offers) == 2

    first = offers[0]

    assert first.source == "dynamic_source"
    assert first.title == "HP Pavilion 14"
    assert first.brand == "HP"
    assert first.category == "laptop"
    assert first.price == Decimal("27999.00")
    assert first.currency == "TRY"
    assert first.availability == "in_stock"
    assert str(first.url).startswith("https://example.com/laptops/hp-pavilion-14")