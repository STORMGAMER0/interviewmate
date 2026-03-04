# InterviewMate Project Context

## What We're Building
InterviewMate is an AI-powered system design interview practice platform. Users can run multi-stage mock interviews, receive feedback, and track progress over time. Stack: FastAPI (API), React (web), PostgreSQL, Llama via Groq.

## What We've Done So Far
- Initialized monorepo layout:
  - `backend/` (FastAPI backend)
  - `frontend/` (React frontend placeholder)
  - `packages/shared/` (shared utilities/types placeholder)
- Backend scaffold:
  - FastAPI app with `/health`
  - JWT auth (login) and user registration + `GET /users/me`
  - Password hashing uses `pbkdf2_sha256` (moved off bcrypt to avoid Windows build issues and 72-byte limit)
- Database:
  - SQLAlchemy models split per entity
  - Alembic migrations set up
  - Postgres defaults configured via `.env`
- Interview sessions MVP:
  - Models: `InterviewSession`, `InterviewStage`, `Message`, `FeedbackReport`
  - Routes split per entity:
    - Sessions: create/list/detail
    - Messages: append message
    - Stages: advance stage
    - Reports: complete + fetch report
- Schemas: one file per entity with request/response models
- Docs:
  - `docs/PRD-summary.md`, `docs/backlog.md`
  - `docs/data-model.md`, `docs/api.md`

## Next Steps (Suggested)
1. Run migrations against local Postgres:
   - `cd backend`
   - `alembic -c alembic.ini upgrade head`
2. Smoke test API endpoints with real DB:
   - Register user → login → create session → add message → advance stage → complete
3. Add basic LLM integration stub:
   - Create an interviewer service that returns canned responses
   - Define interfaces so we can swap Groq later
4. Start frontend scaffold in `frontend/`:
   - Auth flows
   - Sessions list + session detail view

## Notes
- `.env` holds `IM_DATABASE_URL` for local Postgres.
- Use the root venv `C:\Users\eobi8\documents\github\interviewmate\.venv`.
