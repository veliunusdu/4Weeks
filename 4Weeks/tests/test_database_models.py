from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models.base import Base
from app.models.offer import Offer
from app.models.product import Product


def test_product_can_have_offers():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    session = sessionmaker(bind=engine)()
    Base.metadata.create_all(bind=engine)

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
            url="https://example.com/laptops/lenovo-ideapad-5?id=10",
            raw_data={"title": "Lenovo IdeaPad 5"},
        )
    )

    session.add(product)
    session.commit()

    saved_product = session.query(Product).one()
    assert saved_product.normalized_name == "lenovo ideapad 5"
    assert len(saved_product.offers) == 1
    assert saved_product.offers[0].price == Decimal("24999.90")

    session.close()
    engine.dispose()
