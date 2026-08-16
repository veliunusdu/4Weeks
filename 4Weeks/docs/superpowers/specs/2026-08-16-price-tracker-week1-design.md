# Fiyat Takip Data API - Week 1 Design

## Goal

Build the first-week foundation of a price tracking product for laptop offers. The system collects product offers from two learning sources, validates the scraped data, normalizes it, deduplicates repeated offers, stores it in PostgreSQL, and exposes it through a FastAPI API.

Week 1 intentionally focuses on the data pipeline and API foundation. LLM, RAG, agents, scheduling, and notifications are out of scope for this week.

## Scope

The project will live under `C:\codes\projects\4weeks`.

The initial product category is `laptop`.

The first version will use two controlled learning sources:

- `static_source`: HTML parsed with BeautifulSoup.
- `dynamic_source`: JavaScript-rendered page parsed with Playwright.

Using controlled fixtures first keeps the learning focused on architecture, parsing, validation, and persistence. Real ecommerce websites can be added later once the pipeline is stable.

## Architecture

Data flow:

1. Scrapers extract raw offer data.
2. Pydantic schemas validate the extracted fields.
3. Normalization cleans title, brand, price, currency, URL, and availability.
4. Deduplication prevents repeated offers from being inserted.
5. SQLAlchemy persists products and offers to PostgreSQL.
6. FastAPI exposes health, product, and offer endpoints with pagination.

## Core Components

`app/main.py` creates the FastAPI app and includes API routers.

`app/config.py` loads environment settings such as database URL, request timeout, retry count, and app environment.

`app/database.py` configures SQLAlchemy engine/session handling.

`app/models/` contains SQLAlchemy database models.

`app/schemas/` contains Pydantic request and response models.

`app/scrapers/` contains the static and dynamic source scrapers.

`app/services/normalization.py` contains reusable cleaning functions.

`app/services/deduplication.py` contains duplicate detection rules.

`app/services/ingest.py` coordinates scraper output, validation, normalization, deduplication, and database writes.

`app/api/routes/` contains FastAPI routes for health, products, and offers.

`fixtures/` contains controlled HTML/demo source files used by tests and local scraping.

`tests/` contains parser, normalization, deduplication, healthcheck, and API endpoint tests.

## Data Model

`Product` represents the normalized product identity.

Fields:

- `id`
- `normalized_name`
- `brand`
- `category`
- `created_at`

`Offer` represents a price listing from a source.

Fields:

- `id`
- `product_id`
- `source`
- `title`
- `price`
- `currency`
- `availability`
- `url`
- `raw_data`
- `scraped_at`

Deduplication rule for Week 1: an offer is duplicate when `source` and normalized `url` match an existing offer. Product identity can be matched by normalized title and brand.

## API

Initial endpoints:

- `GET /health`
- `GET /products?limit=20&offset=0`
- `GET /products/{id}`
- `GET /offers?limit=20&offset=0`

Pagination will use `limit` and `offset`. Limits will be bounded to avoid accidentally returning too much data.

## Error Handling

Scrapers should use explicit timeouts.

HTTP fetching should support retry for temporary failures.

Parser failures should raise clear errors that include the source name and missing field.

API errors should use `HTTPException` with appropriate status codes.

Database duplicate conflicts should not crash ingestion; they should be logged and skipped.

## Testing

Minimum tests:

- Static parser extracts expected offer fields.
- Dynamic parser extracts expected offer fields.
- Normalization converts price/title/URL consistently.
- Deduplication detects repeated offers.
- `GET /health` returns OK.
- Product list endpoint returns paginated results.

## Out Of Scope For Week 1

- Real ecommerce scraping at production scale.
- LLM recommendations.
- Embeddings or RAG.
- Agent tool calling.
- Background scheduling.
- Email, Telegram, or other notifications.
- Frontend dashboard.

## Acceptance Criteria

Week 1 is complete when:

- The project can be installed from `requirements.txt`.
- Database migrations exist and can create the schema.
- Static and dynamic scrapers produce validated offers.
- Ingestion writes normalized, deduplicated data to PostgreSQL.
- FastAPI exposes the required endpoints.
- The minimum test suite passes.
- `.env.example` and `README.md` explain how to run the project.
