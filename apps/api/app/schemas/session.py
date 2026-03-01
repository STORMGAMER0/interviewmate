from datetime import datetime

from pydantic import BaseModel, Field

from .enums import Difficulty, InteractionMode, SessionStatus
from .message import MessageOut


class SessionCreate(BaseModel):
    topic: str = Field(min_length=1, max_length=100)
    difficulty: Difficulty
    interaction_mode: InteractionMode
    timer_minutes: int | None = Field(default=None, ge=1, le=240)


class SessionSummary(BaseModel):
    id: int
    topic: str
    difficulty: Difficulty
    interaction_mode: InteractionMode
    status: SessionStatus
    started_at: datetime
    completed_at: datetime | None
    overall_score: int | None

    model_config = {"from_attributes": True}


class StageOut(BaseModel):
    id: int
    stage_index: int
    stage_name: str
    score: int | None
    started_at: datetime
    completed_at: datetime | None

    model_config = {"from_attributes": True}


class SessionDetail(SessionSummary):
    stages: list[StageOut]
    messages: list[MessageOut]
