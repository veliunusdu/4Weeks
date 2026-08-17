from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_session
from app.models.offer import Offer
from app.schemas.offer import OfferRead


router = APIRouter(prefix="/offers", tags=["offers"])
SessionDependency = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[OfferRead])
def list_offers(
    session: SessionDependency,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Offer]:
    statement = select(Offer).order_by(Offer.id).limit(limit).offset(offset)
    return list(session.scalars(statement))
