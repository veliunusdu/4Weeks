from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models.base import Base
from app.models.offer import Offer
from app.models.product import Product
from app.services.deduplication import is_duplicate_offer


def test_is_duplicate_offer_matches_source_and_url():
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
            raw_data={},
        )
    )
    session.add(product)
    session.commit()

    assert is_duplicate_offer(
        session,
        source="static_source",
        url="https://example.com/laptops/lenovo-ideapad-5?id=10",
    )
    assert not is_duplicate_offer(
        session,
        source="dynamic_source",
        url="https://example.com/laptops/lenovo-ideapad-5?id=10",
    )

    session.close()
    engine.dispose()
