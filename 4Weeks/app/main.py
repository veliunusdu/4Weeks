import logging

from fastapi import FastAPI

from app.api.routes import health_router, offers_router, products_router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

app = FastAPI(title="Fiyat Takip Data API", version="0.1.0")
app.include_router(health_router)
app.include_router(products_router)
app.include_router(offers_router)
