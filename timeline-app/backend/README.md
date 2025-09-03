# Antares Timeline – Backend (FastAPI)

## Local dev
```bash
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API is now at http://localhost:8000

## Environment
- **DATABASE_URL** (optional): Postgres connection string; if omitted, uses local SQLite at `./data/app.db`
- **CORS_ORIGINS**: Comma-separated list of allowed origins (default `*`).

## Deploy
- Render.com or Railway.app works great. Use:
  - **Build Command:** `pip install -r requirements.txt`
  - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Add **Postgres** and set `DATABASE_URL`.
