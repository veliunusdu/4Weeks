import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.offer import Offer
from app.models.product import Product
from app.schemas.offer import ScrapedOffer
from app.services.deduplication import is_duplicate_offer
from app.services.normalization import normalize_title, normalize_url


logger = logging.getLogger(__name__)


def ingest_offers(session: Session, offers: list[ScrapedOffer]) -> int:
    inserted = 0

    for scraped in offers:
        normalized_url = normalize_url(str(scraped.url))

        if is_duplicate_offer(session, scraped.source, normalized_url):
            logger.info("Skipping duplicate offer: %s %s", scraped.source, normalized_url)
            continue

        product = _get_or_create_product(
            session=session,
            normalized_name=normalize_title(scraped.title),
            brand=scraped.brand.strip(),
            category=scraped.category.strip().lower(),
        )
        product.offers.append(
            Offer(
                source=scraped.source,
                title=scraped.title.strip(),
                price=scraped.price,
                currency=scraped.currency,
                availability=scraped.availability,
                url=normalized_url,
                raw_data=scraped.model_dump(mode="json"),
            )
        )
        inserted += 1

    session.commit()
    return inserted


def _get_or_create_product(
    session: Session,
    normalized_name: str,
    brand: str,
    category: str,
) -> Product:
    statement = select(Product).where(
        Product.normalized_name == normalized_name,
        Product.brand == brand,
        Product.category == category,
    )
    product = session.scalar(statement)

    if product is None:
        product = Product(
            normalized_name=normalized_name,
            brand=brand,
            category=category,
        )
        session.add(product)

    return product
