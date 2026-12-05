# NutriKids – Smart Anganwadi Nutrition & Health Awareness Platform

NutriKids is a child-friendly nutrition and health awareness web application designed for Anganwadi children (ages 3–6), parents, and Anganwadi workers in India, with English and Kannada (ಕನ್ನಡ) support.

## Tech Stack

- **Frontend:** React.js, Vite, React Router, CSS
- **Backend:** Python, FastAPI, SQLAlchemy, Pydantic
- **Database:** SQLite

## Running Locally

### 1. Backend (FastAPI)

```powershell
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

- API Base URL: `http://127.0.0.1:8000`
- Swagger Docs: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

### 2. Frontend (React + Vite)

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

- Website URL: `http://localhost:5173`

## Security & Worker Authentication

- Child growth-monitoring endpoints (`/api/children/*`) are protected by signed bearer token authentication (`POST /api/auth/login`).
- Demo worker code: `AWW-DEMO-01`. Configure `AUTH_SECRET_KEY` and `WORKER_PASSCODE` in `backend/.env` before production deployment.
- All sample records are non-identifying demonstration placeholders.

## Database Setup & Backup

- SQLite tables are automatically created and seeded with initial educational content on backend startup (`init_db()` + `seed_database()`).
- To back up the SQLite database, stop the backend (or use SQLite `.backup`) and copy `backend/nutrikids.db` to a secure backup location.

## Deployment Preparation

1. **Backend:** Deploy FastAPI with `uvicorn app.main:app --host 0.0.0.0 --port 8000` (e.g., Render, Railway, or a VM). Set `AUTH_SECRET_KEY`, `WORKER_PASSCODE`, `ALLOWED_ORIGINS` (your production frontend URL), and `DATABASE_URL`.
2. **Frontend:** Set `VITE_API_BASE_URL` in `frontend/.env` to your deployed backend URL, then run `npm.cmd run build` and deploy the `frontend/dist/` folder (e.g., Vercel, Netlify, or Cloudflare Pages).
