from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..deps import get_current_user, get_db
from ..models import Message, User
from ..schemas import MessageCreate, MessageOut
from ..services import get_active_stage, get_interviewer, get_session_or_404

router = APIRouter(prefix="/sessions", tags=["messages"])


@router.post("/{session_id}/messages", response_model=MessageOut, status_code=201)
def add_message(
    session_id: int,
    payload: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> MessageOut:
    session = get_session_or_404(db, session_id, current_user.id)
    if session.status != "in_progress":
        raise HTTPException(status_code=400, detail="Session is not active")

    active_stage = get_active_stage(db, session.id)

    message = Message(
        session_id=session.id,
        stage_id=active_stage.id if active_stage else None,
        role=payload.role.value,
        content=payload.content,
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


@router.post("/{session_id}/reply", response_model=MessageOut, status_code=201)
def generate_reply(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> MessageOut:
    session = get_session_or_404(db, session_id, current_user.id)
    if session.status != "in_progress":
        raise HTTPException(status_code=400, detail="Session is not active")

    messages = (
        db.query(Message)
        .filter(Message.session_id == session.id)
        .order_by(Message.created_at.asc())
        .all()
    )
    active_stage = get_active_stage(db, session.id)

    interviewer = get_interviewer()
    reply_text = interviewer.generate_reply(session, messages, active_stage)

    reply = Message(
        session_id=session.id,
        stage_id=active_stage.id if active_stage else None,
        role="assistant",
        content=reply_text,
    )
    db.add(reply)
    db.commit()
    db.refresh(reply)
    return reply
