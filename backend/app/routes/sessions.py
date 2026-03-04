from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..deps import get_current_user, get_db
from ..models import InterviewSession, InterviewStage, User
from ..schemas import SessionCreate, SessionDetail, SessionSummary
from ..services import STAGES, get_session_or_404

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("", response_model=SessionSummary, status_code=status.HTTP_201_CREATED)
def create_session(
    payload: SessionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SessionSummary:
    session = InterviewSession(
        user_id=current_user.id,
        topic=payload.topic,
        difficulty=payload.difficulty.value,
        interaction_mode=payload.interaction_mode.value,
        timer_minutes=payload.timer_minutes,
        status="in_progress",
    )
    db.add(session)
    db.flush()

    stage = InterviewStage(
        session_id=session.id,
        stage_index=1,
        stage_name=STAGES[0],
    )
    db.add(stage)
    db.commit()
    db.refresh(session)
    return session


@router.get("", response_model=list[SessionSummary])
def list_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[SessionSummary]:
    return (
        db.query(InterviewSession)
        .filter(InterviewSession.user_id == current_user.id)
        .order_by(InterviewSession.started_at.desc())
        .all()
    )


@router.get("/{session_id}", response_model=SessionDetail)
def get_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SessionDetail:
    session = get_session_or_404(db, session_id, current_user.id)
    return session
