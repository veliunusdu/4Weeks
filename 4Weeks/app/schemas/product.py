from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductRead(BaseModel):
    id: int
    normalized_name: str
    brand: str
    category: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
