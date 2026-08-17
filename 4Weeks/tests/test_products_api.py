from app.models.product import Product


def test_list_products_returns_paginated_products(client, db_session):
    db_session.add_all(
        [
            Product(
                normalized_name="lenovo ideapad 5",
                brand="Lenovo",
                category="laptop",
            ),
            Product(
                normalized_name="asus vivobook 15",
                brand="Asus",
                category="laptop",
            ),
        ]
    )
    db_session.commit()

    response = client.get("/products?limit=1&offset=1")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["normalized_name"] == "asus vivobook 15"


def test_get_product_returns_product(client, db_session):
    product = Product(
        normalized_name="lenovo ideapad 5",
        brand="Lenovo",
        category="laptop",
    )
    db_session.add(product)
    db_session.commit()

    response = client.get(f"/products/{product.id}")

    assert response.status_code == 200
    assert response.json()["brand"] == "Lenovo"


def test_get_product_returns_404_for_missing_product(client):
    response = client.get("/products/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}
