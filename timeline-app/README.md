# Antares Timeline (Lightweight Web App)

This repo contains a **drag-and-drop timeline** web app:
- **Frontend:** React + Tailwind + `react-calendar-timeline`
- **Backend:** FastAPI + SQLAlchemy (SQLite by default; Postgres-ready)
- **Features:**
  - Rows for **people/roles**
  - **Templates** (predefined projects/blocks) draggable from sidebar
  - **Drag** blocks across rows/dates, **resize** to change duration
  - Data **persisted** in DB
  - Color-coded categories similar to your spreadsheet

## Quickstart (Local)
### 1) Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
API: http://localhost:8000/docs

### 2) Frontend
```bash
cd ../frontend
npm install
npm run dev
```
UI: http://localhost:5173

> Drag a template from the left pane onto the timeline to create a block.
> Move/resize blocks; changes are saved automatically.

## Deploy
### Backend (Render.com example)
1. Push this folder to a GitHub repo.
2. Create a **Render** _Web Service_ from the `backend` folder.
   - Runtime: Python
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Add a **Render Postgres** database and set `DATABASE_URL` env var on the service.
4. (Optional) Set `CORS_ORIGINS` to your frontend URL.

### Frontend (Netlify example)
1. Create a **Netlify** site from the `frontend` folder.
2. Build command: `npm run build`, Publish directory: `dist`
3. Env var `VITE_API_BASE_URL` pointing to your backend URL.

That's it. You can iterate quickly by pushing code changes.

## Importing From Excel (later)
We can add a small importer to read the "Overall Plan (Timeline)" sheet and pre-seed:
- **Groups** (people/roles)
- **Blocks** per row/date range
- **Templates** inferred from colors/labels
