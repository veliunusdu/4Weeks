from datetime import datetime
from decimal import Decimal
from typing import Any

from pydantic import BaseModel, ConfigDict, HttpUrl


class ScrapedOffer(BaseModel):
    source: str
    title: str
    brand: str
    category: str
    price: Decimal
    currency: str
    availability: str
    url: HttpUrl


class OfferRead(BaseModel):
    id: int
    product_id: int
    source: str
    title: str
    price: Decimal
    currency: str
    availability: str
    url: str
    raw_data: dict[str, Any]
    scraped_at: datetime

    model_config = ConfigDict(from_attributes=True)
