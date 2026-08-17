from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.offer import Offer


def is_duplicate_offer(session: Session, source: str, url: str) -> bool:
    statement = select(Offer.id).where(
        Offer.source == source,
        Offer.url == url,
    )
    return session.execute(statement).first() is not None
