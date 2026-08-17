from decimal import Decimal

from app.models.offer import Offer
from app.models.product import Product


def test_list_offers_returns_paginated_offers(client, db_session):
    product = Product(
        normalized_name="lenovo ideapad 5",
        brand="Lenovo",
        category="laptop",
    )
    product.offers.append(
        Offer(
            source="static_source",
            title="Lenovo IdeaPad 5",
            price=Decimal("24999.90"),
            currency="TRY",
            availability="in_stock",
            url="https://example.com/laptop?id=10",
            raw_data={},
        )
    )
    db_session.add(product)
    db_session.commit()

    response = client.get("/offers?limit=10&offset=0")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["source"] == "static_source"
    assert response.json()[0]["product_id"] == product.id
