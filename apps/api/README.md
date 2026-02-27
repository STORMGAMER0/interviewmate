# API

Minimal FastAPI app scaffold.

## Run (dev)
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Health check
`GET /health`

## Auth endpoints
- `POST /auth/register` body: `{ "email": "...", "password": "..." }`
- `POST /auth/login` body: `{ "email": "...", "password": "..." }`
- `GET /auth/me` requires `Authorization: Bearer <token>`

## Config
Env vars (optional):
- `IM_SECRET_KEY` (default: `change-me`)
- `IM_ACCESS_TOKEN_EXPIRE_MINUTES` (default: `1440`)
- `IM_DATABASE_URL` (default: `postgresql+psycopg://postgres:postgres@localhost:5432/interviewmate`)

## Migrations (Alembic)
Initialize DB:
```bash
alembic -c alembic.ini upgrade head
```

Create a new migration (autogenerate):
```bash
alembic -c alembic.ini revision --autogenerate -m "message"
```
