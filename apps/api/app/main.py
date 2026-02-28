from fastapi import FastAPI

from .routes.auth import router as auth_router
from .routes.health import router as health_router
from .routes.messages import router as messages_router
from .routes.reports import router as reports_router
from .routes.sessions import router as sessions_router
from .routes.stages import router as stages_router
from .routes.users import router as users_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="InterviewMate API",
        version="0.1.0",
    )

    app.include_router(health_router)
    app.include_router(auth_router)
    app.include_router(users_router)
    app.include_router(sessions_router)
    app.include_router(messages_router)
    app.include_router(stages_router)
    app.include_router(reports_router)
    return app


app = create_app()
