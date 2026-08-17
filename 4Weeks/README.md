# Fiyat Takip Data API

İki kontrollü kaynaktan laptop tekliflerini çıkaran, Pydantic ile doğrulayan,
normalize edip tekrarları eleyen ve FastAPI üzerinden sunan dört haftalık öğrenme
projesinin ilk hafta sürümüdür.

## Akış

```text
Statik HTML / JavaScript sayfası
              ↓
BeautifulSoup / Playwright
              ↓
Pydantic doğrulama
              ↓
Normalizasyon + deduplication
              ↓
PostgreSQL + SQLAlchemy
              ↓
FastAPI
```

## Kurulum

PowerShell içinde:

```powershell
cd C:\Codes\Projects\4Weeks
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
Copy-Item .env.example .env
```

`.env` içindeki `DATABASE_URL`, yerel PostgreSQL veritabanınızı göstermelidir.

## Veritabanı migration

```powershell
python -m alembic upgrade head
```

Uygulama geliştirme ortamında PostgreSQL kullanır. Otomatik testler hızlı ve
izole çalışabilmek için geçici SQLite veritabanları kullanır.

## Testler

```powershell
python -m pytest -v
```

Testler Pydantic şemasını, normalizasyonu, statik ve dinamik parser'ları,
SQLAlchemy modellerini, deduplication/ingestion davranışını, migration'ı ve API
endpointlerini kapsar.

## API'yi çalıştırma

```powershell
python -m uvicorn app.main:app --reload
```

Swagger arayüzü: `http://127.0.0.1:8000/docs`

Temel endpointler:

- `GET /health`
- `GET /products?limit=20&offset=0`
- `GET /products/{id}`
- `GET /offers?limit=20&offset=0`

`limit` değeri 1–100 arasında olmalıdır; `offset` sıfır veya daha büyük olmalıdır.

## Kaynaklar

- `fixtures/static_source.html`: BeautifulSoup ile okunan ilk HTML.
- `fixtures/dynamic_source.html`: JavaScript çalıştıktan sonra Playwright ile okunan sayfa.

Hafta 1 gerçek e-ticaret sitelerine istek göndermez. Timeout ve retry ayarları
`.env.example` içinde sonraki HTTP kaynakları için hazır tutulur.
