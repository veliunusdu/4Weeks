from decimal import Decimal

from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

from app.models.base import Base
from app.models.offer import Offer
from app.models.product import Product
from app.schemas.offer import ScrapedOffer
from app.services.ingest import ingest_offers


def test_ingest_normalizes_and_skips_duplicate_offer():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    session = sessionmaker(bind=engine)()
    Base.metadata.create_all(bind=engine)

    scraped = ScrapedOffer(
        source="static_source",
        title="  Lenovo   IdeaPad  5 ",
        brand="Lenovo",
        category="laptop",
        price=Decimal("24999.90"),
        currency="TRY",
        availability="in_stock",
        url="https://example.com/laptop?utm_source=test&id=10",
    )

    assert ingest_offers(session, [scraped]) == 1
    assert ingest_offers(session, [scraped]) == 0

    product = session.scalar(select(Product))
    offer = session.scalar(select(Offer))

    assert product is not None
    assert product.normalized_name == "lenovo ideapad 5"
    assert offer is not None
    assert offer.url == "https://example.com/laptop?id=10"
    assert session.query(Offer).count() == 1

    session.close()
    engine.dispose()
