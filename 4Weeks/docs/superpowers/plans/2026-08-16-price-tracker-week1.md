# Price Tracker Week 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the Week 1 foundation for a laptop price tracking data API.

**Architecture:** The system parses two controlled learning sources, validates scraped offers with Pydantic, normalizes and deduplicates them, persists data with SQLAlchemy, and exposes read endpoints with FastAPI. SQLite will be used for tests, while `.env.example` documents PostgreSQL for local development.

**Tech Stack:** Python, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, httpx, BeautifulSoup, Playwright, pytest.

## Global Constraints

- Project path: `C:\codes\projects\4weeks`.
- Initial category: `laptop`.
- Week 1 uses controlled static and dynamic learning fixtures.
- Real ecommerce scraping is out of scope for Week 1.
- API pagination uses bounded `limit` and `offset`.
- Duplicate offer rule: duplicate when `source` and normalized `url` match an existing offer.
- Product identity rule: product can be matched by normalized title and brand.
- Minimum endpoints: `GET /health`, `GET /products`, `GET /products/{id}`, `GET /offers`.
- Minimum tests: static parser, dynamic parser, normalization, deduplication, healthcheck, product endpoint.

---

## File Structure

Create these files:

- `requirements.txt`: runtime and test dependencies.
- `.env.example`: example environment variables.
- `README.md`: setup, test, scrape, and API run instructions.
- `app/__init__.py`: package marker.
- `app/main.py`: FastAPI app factory and router registration.
- `app/config.py`: environment settings.
- `app/database.py`: SQLAlchemy engine/session helpers.
- `app/models/__init__.py`: exports SQLAlchemy models.
- `app/models/base.py`: shared declarative base.
- `app/models/product.py`: `Product` ORM model.
- `app/models/offer.py`: `Offer` ORM model.
- `app/schemas/__init__.py`: schema exports.
- `app/schemas/offer.py`: scraped offer validation and API response schemas.
- `app/schemas/product.py`: API product response schemas.
- `app/scrapers/__init__.py`: scraper exports.
- `app/scrapers/errors.py`: parser exception type.
- `app/scrapers/static_source.py`: BeautifulSoup parser for static fixture.
- `app/scrapers/dynamic_source.py`: Playwright parser for dynamic fixture.
- `app/services/__init__.py`: service exports.
- `app/services/normalization.py`: title, price, URL, and availability normalization.
- `app/services/deduplication.py`: duplicate detection helpers.
- `app/services/ingest.py`: end-to-end ingestion service.
- `app/api/__init__.py`: API package marker.
- `app/api/routes/__init__.py`: route package marker.
- `app/api/routes/health.py`: health endpoint.
- `app/api/routes/products.py`: product endpoints.
- `app/api/routes/offers.py`: offer endpoints.
- `fixtures/static_source.html`: static laptop offers.
- `fixtures/dynamic_source.html`: dynamic laptop offers created by JavaScript.
- `tests/conftest.py`: test app and database fixtures.
- `tests/test_static_parser.py`: static parser test.
- `tests/test_dynamic_parser.py`: dynamic parser test.
- `tests/test_normalization.py`: normalization tests.
- `tests/test_deduplication.py`: deduplication tests.
- `tests/test_health.py`: API health test.
- `tests/test_products_api.py`: product endpoint test.

---

### Task 1: Project Skeleton And Dependencies

**Files:**
- Create: `requirements.txt`
- Create: `.env.example`
- Create: `README.md`
- Create: package marker files listed in File Structure

**Interfaces:**
- Produces: importable `app` package and documented dependency setup.

- [ ] **Step 1: Create dependency list**

`requirements.txt` content:

```text
fastapi>=0.115
uvicorn[standard]>=0.30
pydantic>=2.8
pydantic-settings>=2.4
sqlalchemy>=2.0
alembic>=1.13
psycopg[binary]>=3.2
httpx>=0.27
beautifulsoup4>=4.12
playwright>=1.45
pytest>=8.2
pytest-asyncio>=0.23
```

- [ ] **Step 2: Create environment example**

`.env.example` content:

```text
APP_ENV=local
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/price_tracker
REQUEST_TIMEOUT_SECONDS=10
REQUEST_RETRY_COUNT=2
```

- [ ] **Step 3: Create README with commands**

Include these commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest -v
uvicorn app.main:app --reload
```

- [ ] **Step 4: Create package markers**

Create empty `__init__.py` files under `app`, `app/models`, `app/schemas`, `app/scrapers`, `app/services`, `app/api`, and `app/api/routes`.

- [ ] **Step 5: Verify package imports**

Run:

```powershell
python -c "import app; print('ok')"
```

Expected: prints `ok`.

- [ ] **Step 6: Commit**

```powershell
git add 4Weeks
 git commit -m "chore: add price tracker project skeleton"
```

---

### Task 2: Schemas, Normalization, And Parser Tests

**Files:**
- Create: `app/schemas/offer.py`
- Create: `app/scrapers/errors.py`
- Create: `app/services/normalization.py`
- Create: `fixtures/static_source.html`
- Create: `tests/test_normalization.py`
- Create: `tests/test_static_parser.py`

**Interfaces:**
- Produces: `ScrapedOffer`, `normalize_title`, `normalize_url`, `parse_price`, `normalize_availability`, `ParserError`.
- Consumes: no app database code.

- [ ] **Step 1: Write normalization tests**

Test expected behavior:

```python
from decimal import Decimal

from app.services.normalization import normalize_availability, normalize_title, normalize_url, parse_price


def test_normalize_title_collapses_spaces_and_lowercases():
    assert normalize_title("  Lenovo   IdeaPad  5  ") == "lenovo ideapad 5"


def test_parse_price_handles_turkish_format():
    assert parse_price("24.999,90 TL") == Decimal("24999.90")


def test_normalize_url_removes_tracking_query_params():
    assert normalize_url("https://example.com/laptop?utm_source=x&id=10") == "https://example.com/laptop?id=10"


def test_normalize_availability_maps_stock_text():
    assert normalize_availability("Stokta var") == "in_stock"
```

- [ ] **Step 2: Run normalization tests and verify failure**

Run:

```powershell
pytest tests/test_normalization.py -v
```

Expected: FAIL because implementation does not exist.

- [ ] **Step 3: Implement `normalization.py`**

Functions:

```python
from decimal import Decimal
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def normalize_title(value: str) -> str:
    return " ".join(value.strip().lower().split())


def parse_price(value: str) -> Decimal:
    cleaned = value.replace("TL", "").replace("₺", "").strip()
    cleaned = cleaned.replace(".", "").replace(",", ".")
    return Decimal(cleaned)


def normalize_url(value: str) -> str:
    parts = urlsplit(value.strip())
    query = [(key, val) for key, val in parse_qsl(parts.query) if not key.startswith("utm_")]
    return urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/"), urlencode(query), ""))


def normalize_availability(value: str) -> str:
    text = " ".join(value.strip().lower().split())
    if "stokta" in text or "available" in text:
        return "in_stock"
    if "tükendi" in text or "out of stock" in text:
        return "out_of_stock"
    return "unknown"
```

- [ ] **Step 4: Implement `ScrapedOffer` and `ParserError`**

`ScrapedOffer` fields:

```python
from decimal import Decimal
from pydantic import BaseModel, HttpUrl


class ScrapedOffer(BaseModel):
    source: str
    title: str
    brand: str
    category: str
    price: Decimal
    currency: str
    availability: str
    url: HttpUrl
```

`ParserError`:

```python
class ParserError(RuntimeError):
    def __init__(self, source: str, field: str) -> None:
        super().__init__(f"{source} parser could not find required field: {field}")
        self.source = source
        self.field = field
```

- [ ] **Step 5: Write static parser test and fixture**

Fixture should contain two `.offer-card` elements with fields: `.title`, `.brand`, `.price`, `.availability`, and `a.details`.

Test should assert two offers, first title `Lenovo IdeaPad 5`, first price `Decimal("24999.90")`, category `laptop`, source `static_source`.

- [ ] **Step 6: Implement `static_source.py`**

Expose:

```python
def parse_static_source(html: str) -> list[ScrapedOffer]:
```

Use BeautifulSoup CSS selectors. Raise `ParserError("static_source", field_name)` if a required element is missing.

- [ ] **Step 7: Run parser and normalization tests**

Run:

```powershell
pytest tests/test_normalization.py tests/test_static_parser.py -v
```

Expected: PASS.

- [ ] **Step 8: Commit**

```powershell
git add 4Weeks
 git commit -m "feat: add static parser and normalization"
```

---

### Task 3: Dynamic Parser With Playwright

**Files:**
- Create: `fixtures/dynamic_source.html`
- Create: `app/scrapers/dynamic_source.py`
- Create: `tests/test_dynamic_parser.py`

**Interfaces:**
- Consumes: `ScrapedOffer`, `parse_price`, `normalize_availability`.
- Produces: `async def parse_dynamic_source(file_url: str) -> list[ScrapedOffer]`.

- [ ] **Step 1: Create dynamic fixture**

The HTML should initially contain an empty `#offers` element. A script should append two `.offer-card` elements after `setTimeout(..., 100)`.

- [ ] **Step 2: Write dynamic parser test**

Test should convert fixture path to URI and call:

```python
offers = await parse_dynamic_source(fixture_path.as_uri())
```

Assert two offers and source `dynamic_source`.

- [ ] **Step 3: Run test and verify failure**

Run:

```powershell
pytest tests/test_dynamic_parser.py -v
```

Expected: FAIL because parser does not exist.

- [ ] **Step 4: Implement Playwright parser**

Use:

```python
from playwright.async_api import async_playwright
```

Flow:

```python
async with async_playwright() as p:
    browser = await p.chromium.launch(headless=True)
    page = await browser.new_page()
    await page.goto(file_url)
    await page.wait_for_selector(".offer-card")
    cards = await page.locator(".offer-card").all()
    ...
    await browser.close()
```

- [ ] **Step 5: Run dynamic parser test**

Run:

```powershell
pytest tests/test_dynamic_parser.py -v
```

Expected: PASS if Playwright Chromium is installed. If it fails with missing browser, run `playwright install chromium` and retry.

- [ ] **Step 6: Commit**

```powershell
git add 4Weeks
 git commit -m "feat: add dynamic parser"
```

---

### Task 4: Database Models, Deduplication, And Ingestion

**Files:**
- Create: `app/models/base.py`
- Create: `app/models/product.py`
- Create: `app/models/offer.py`
- Create: `app/database.py`
- Create: `app/config.py`
- Create: `app/services/deduplication.py`
- Create: `app/services/ingest.py`
- Create: `tests/conftest.py`
- Create: `tests/test_deduplication.py`

**Interfaces:**
- Consumes: `ScrapedOffer`, normalization helpers.
- Produces: `Product`, `Offer`, `get_session`, `is_duplicate_offer`, `ingest_offers`.

- [ ] **Step 1: Write deduplication test**

Use two offers with same `source` and normalized URL. Assert duplicate helper returns true after first insert.

- [ ] **Step 2: Create SQLAlchemy models**

`Product`: `id`, `normalized_name`, `brand`, `category`, `created_at`, relationship `offers`.

`Offer`: `id`, `product_id`, `source`, `title`, `price`, `currency`, `availability`, `url`, `raw_data`, `scraped_at`.

Add unique constraint on `Offer.source` and `Offer.url`.

- [ ] **Step 3: Create test database fixture**

Use in-memory SQLite for tests:

```python
engine = create_engine("sqlite+pysqlite:///:memory:")
TestingSessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)
```

- [ ] **Step 4: Implement deduplication helper**

Signature:

```python
def is_duplicate_offer(session: Session, source: str, url: str) -> bool:
```

Return `True` when an `Offer` row exists for source and URL.

- [ ] **Step 5: Implement ingestion service**

Signature:

```python
def ingest_offers(session: Session, offers: list[ScrapedOffer]) -> int:
```

Behavior:

- Normalize title and URL.
- Find or create `Product` by normalized title, brand, and category.
- Skip existing offer duplicates.
- Insert new offer rows.
- Commit once.
- Return count of inserted offers.

- [ ] **Step 6: Run database service tests**

Run:

```powershell
pytest tests/test_deduplication.py -v
```

Expected: PASS.

- [ ] **Step 7: Commit**

```powershell
git add 4Weeks
 git commit -m "feat: add persistence and ingestion"
```

---

### Task 5: FastAPI Endpoints And API Tests

**Files:**
- Create: `app/main.py`
- Create: `app/api/routes/health.py`
- Create: `app/api/routes/products.py`
- Create: `app/api/routes/offers.py`
- Create: `app/schemas/product.py`
- Modify: `tests/conftest.py`
- Create: `tests/test_health.py`
- Create: `tests/test_products_api.py`

**Interfaces:**
- Consumes: database session, `Product`, `Offer`.
- Produces: FastAPI `app`, `/health`, `/products`, `/products/{id}`, `/offers`.

- [ ] **Step 1: Write health endpoint test**

Use FastAPI `TestClient`. Assert `GET /health` returns `200` and body `{"status": "ok"}`.

- [ ] **Step 2: Write product list test**

Seed one product through the test database fixture. Assert `GET /products?limit=10&offset=0` returns status `200`, a list with one item, and includes `normalized_name`.

- [ ] **Step 3: Run API tests and verify failure**

Run:

```powershell
pytest tests/test_health.py tests/test_products_api.py -v
```

Expected: FAIL because app/routes are not implemented.

- [ ] **Step 4: Implement API routes**

`/health` returns:

```python
{"status": "ok"}
```

`/products` accepts bounded `limit` and `offset` query params.

`/products/{id}` returns `404` using `HTTPException` when product is missing.

`/offers` returns paginated offers.

- [ ] **Step 5: Wire routers in `app/main.py`**

Create app:

```python
from fastapi import FastAPI

app = FastAPI(title="Fiyat Takip Data API")
```

Include health, product, and offer routers.

- [ ] **Step 6: Run API tests**

Run:

```powershell
pytest tests/test_health.py tests/test_products_api.py -v
```

Expected: PASS.

- [ ] **Step 7: Commit**

```powershell
git add 4Weeks
 git commit -m "feat: add price tracker api"
```

---

### Task 6: Alembic, Final Docs, And Full Verification

**Files:**
- Create: `alembic.ini`
- Create: `alembic/env.py`
- Create: `alembic/versions/20260816_0001_create_price_tracker_tables.py`
- Modify: `README.md`

**Interfaces:**
- Consumes: SQLAlchemy `Base`, `Product`, `Offer`.
- Produces: migration that creates `products` and `offers` tables.

- [ ] **Step 1: Add Alembic configuration**

`alembic.ini` should point to `script_location = alembic`.

`alembic/env.py` should import `Base.metadata` and read database URL from settings.

- [ ] **Step 2: Add initial migration**

Migration creates `products` and `offers`, including indexes and the unique constraint on source/url.

- [ ] **Step 3: Update README**

Document:

```powershell
alembic upgrade head
pytest -v
uvicorn app.main:app --reload
```

Explain that tests use SQLite, while local development should use PostgreSQL through `DATABASE_URL`.

- [ ] **Step 4: Run full test suite**

Run:

```powershell
pytest -v
```

Expected: PASS.

- [ ] **Step 5: Commit**

```powershell
git add 4Weeks
 git commit -m "chore: add migrations and docs"
```

---

## Self-Review

Spec coverage:

- Two data sources: Tasks 2 and 3.
- Static scraping: Task 2.
- Dynamic scraping: Task 3.
- Pydantic validation: Task 2.
- Normalization: Task 2.
- PostgreSQL-ready schema: Tasks 4 and 6.
- SQLAlchemy: Task 4.
- Alembic migration: Task 6.
- FastAPI API: Task 5.
- Pagination: Task 5.
- Retry/timeout: documented in settings and reserved for HTTP fetchers; controlled fixtures do not require outbound HTTP in Week 1.
- Logging: ingestion duplicate handling should log skipped offers in Task 4.
- Deduplication: Task 4.
- `.env.example`: Task 1.
- README: Tasks 1 and 6.
- Tests: Tasks 2 through 6.

Open-item scan: no unfinished markers are intended in the implementation plan.

Type consistency: parser functions return `list[ScrapedOffer]`; ingestion consumes `list[ScrapedOffer]`; API reads SQLAlchemy `Product` and `Offer` rows.
