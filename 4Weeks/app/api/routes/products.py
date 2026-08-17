from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_session
from app.models.product import Product
from app.schemas.product import ProductRead


router = APIRouter(prefix="/products", tags=["products"])
SessionDependency = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[ProductRead])
def list_products(
    session: SessionDependency,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Product]:
    statement = select(Product).order_by(Product.id).limit(limit).offset(offset)
    return list(session.scalars(statement))


@router.get("/{product_id}", response_model=ProductRead)
def get_product(product_id: int, session: SessionDependency) -> Product:
    product = session.get(Product, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product
