# Fiyat Takip Data API

Week 1 project for learning scraping, validation, normalization, persistence, and FastAPI.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest -v
uvicorn app.main:app --reload
```

## Environment

Copy `.env.example` to `.env` and update `DATABASE_URL` for your PostgreSQL database.

Tests use SQLite in memory. Local development is designed for PostgreSQL.
