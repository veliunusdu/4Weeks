from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.offer import ScrapedOffer


def test_scraped_offer_accepts_valid_offer_data():
    offer = ScrapedOffer(
        source="static_source",
        title="Lenovo IdeaPad 5",
        brand="Lenovo",
        category="laptop",
        price=Decimal("24999.90"),
        currency="TRY",
        availability="in_stock",
        url="https://example.com/laptops/lenovo-ideapad-5",
    )

    assert offer.source == "static_source"
    assert offer.title == "Lenovo IdeaPad 5"
    assert offer.brand == "Lenovo"
    assert offer.category == "laptop"
    assert offer.price == Decimal("24999.90")
    assert offer.currency == "TRY"
    assert offer.availability == "in_stock"
    assert str(offer.url) == "https://example.com/laptops/lenovo-ideapad-5"


def test_scraped_offer_rejects_invalid_url():
    with pytest.raises(ValidationError):
        ScrapedOffer(
            source="static_source",
            title="Lenovo IdeaPad 5",
            brand="Lenovo",
            category="laptop",
            price=Decimal("24999.90"),
            currency="TRY",
            availability="in_stock",
            url="not-a-url",
        )