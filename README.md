# Marketplace

A multi-seller online marketplace: **Vue 3** frontend, **FastAPI** backend, **MySQL** database.

The full plan (screens, tables, build order, rules) is in [docs/plan.md](docs/plan.md).

## Folders

```
marketplace/
├── backend/            FastAPI app (Python)
│   ├── app/
│   │   ├── main.py         creates the app, CORS, routers
│   │   ├── config.py       reads settings from .env
│   │   ├── database.py     MySQL connection + session per request
│   │   ├── models.py       database tables (SQLAlchemy)
│   │   ├── schemas.py      JSON shapes (Pydantic)
│   │   └── routers/        API endpoints, one file per feature
│   ├── tests/          pytest tests (run on SQLite, no MySQL needed)
│   ├── seed.py         creates tables + one sample product
│   ├── api.http        requests to try in VS Code
│   └── .env.example    copy to .env
├── frontend/           Vue 3 + Vite app
└── docs/plan.md
```

## Requirements

- Python 3.12+
- Node.js 20+
- MySQL 8

## 1. Database (once)

Log in to MySQL as root and run (choose your own password):

```sql
CREATE DATABASE marketplace CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'marketplace'@'localhost' IDENTIFIED BY 'choose-a-password';
GRANT ALL PRIVILEGES ON marketplace.* TO 'marketplace'@'localhost';
```

## 2. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env        # then put your MySQL password in .env
python seed.py                # creates tables + first product
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000/api/products
- Interactive docs: http://127.0.0.1:8000/docs
- Tests: `pytest`

## 3. Frontend (second terminal)

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Vite forwards `/api/...` to the backend.

## Git workflow

One branch and one pull request per feature (see the build order in `docs/plan.md`):

```powershell
git switch main
git pull
git switch -c accounts
# ...work, commit...
git push -u origin accounts
gh pr create --fill
```

Before every commit, check that `git status` doesn't list `.env` or `node_modules`.
