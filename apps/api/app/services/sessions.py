from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models import InterviewSession, InterviewStage

STAGES = [
    "Requirements Gathering",
    "High-Level Design",
    "Deep Dive",
    "Scaling & Bottlenecks",
    "Trade-offs",
]


def get_session_or_404(db: Session, session_id: int, user_id: int) -> InterviewSession:
    session = (
        db.query(InterviewSession)
        .filter(InterviewSession.id == session_id, InterviewSession.user_id == user_id)
        .first()
    )
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")
    return session


def get_active_stage(db: Session, session_id: int) -> InterviewStage | None:
    return (
        db.query(InterviewStage)
        .filter(InterviewStage.session_id == session_id)
        .order_by(InterviewStage.stage_index.desc())
        .first()
    )
