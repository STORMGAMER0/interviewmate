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
- `POST /auth/login` body: `{ "email": "...", "password": "..." }`

## Users endpoints
- `POST /users` body: `{ "email": "...", "password": "..." }`
- `GET /users/me` requires `Authorization: Bearer <token>`

## Sessions endpoints
- `POST /sessions` create interview session
- `GET /sessions` list sessions
- `GET /sessions/{id}` session detail
- `POST /sessions/{id}/messages` add message
- `POST /sessions/{id}/reply` generate assistant reply (stub)
- `POST /sessions/{id}/advance` advance stage
- `POST /sessions/{id}/complete` complete session + report
- `GET /sessions/{id}/report` fetch report

## Schema layout
Schemas are organized one file per entity:
- `app/schemas/auth.py`
- `app/schemas/user.py`
- `app/schemas/session.py`
- `app/schemas/message.py`
- `app/schemas/report.py`
- `app/schemas/enums.py`

## Config
Env vars (optional):
- `IM_SECRET_KEY` (default: `change-me`)
- `IM_ACCESS_TOKEN_EXPIRE_MINUTES` (default: `1440`)
- `IM_DATABASE_URL` (default: `postgresql+psycopg://postgres:postgres@localhost:5432/interviewmate`)
- `IM_GROQ_API_KEY` (enable live interviewer replies via Groq)
- `IM_GROQ_MODEL` (default: `llama-3.3-70b-versatile`)

## Migrations (Alembic)
Initialize DB:
```bash
alembic -c alembic.ini upgrade head
```

Create a new migration (autogenerate):
```bash
alembic -c alembic.ini revision --autogenerate -m "message"
```
