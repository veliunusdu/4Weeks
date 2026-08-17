from decimal import Decimal

from app.services.normalization import (
    normalize_availability,
    normalize_title,
    normalize_url,
    parse_price,
)


def test_normalize_title_collapses_spaces_and_lowercases():
    result = normalize_title("  Lenovo   IdeaPad  5  ")

    assert result == "lenovo ideapad 5"


def test_parse_price_handles_turkish_format():
    result = parse_price("24.999,90 TL")

    assert result == Decimal("24999.90")


def test_normalize_url_removes_tracking_query_params():
    result = normalize_url("https://example.com/laptop?utm_source=x&id=10")

    assert result == "https://example.com/laptop?id=10"


def test_normalize_availability_maps_stock_text():
    result = normalize_availability("Stokta var")

    assert result == "in_stock"