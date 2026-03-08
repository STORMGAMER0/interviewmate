from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..deps import get_current_user, get_db
from ..models import InterviewStage, User
from ..schemas import StageOut
from ..services import STAGES, get_active_stage, get_session_or_404

router = APIRouter(prefix="/sessions", tags=["stages"])


@router.post("/{session_id}/advance", response_model=StageOut)
def advance_stage(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> StageOut:
    session = get_session_or_404(db, session_id, current_user.id)
    if session.status != "in_progress":
        raise HTTPException(status_code=400, detail="Session is not active")

    current_stage = get_active_stage(db, session.id)
    if not current_stage:
        raise HTTPException(status_code=400, detail="No stage to advance")

    if current_stage.stage_index >= len(STAGES):
        raise HTTPException(status_code=400, detail="Already at final stage")

    current_stage.completed_at = datetime.now(timezone.utc)
    next_index = current_stage.stage_index + 1
    next_stage = InterviewStage(
        session_id=session.id,
        stage_index=next_index,
        stage_name=STAGES[next_index - 1],
    )
    db.add(next_stage)
    db.commit()
    db.refresh(next_stage)
    return next_stage

