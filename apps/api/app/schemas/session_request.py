from pydantic import BaseModel, Field

from .enums import Difficulty, InteractionMode


class SessionCreate(BaseModel):
    topic: str = Field(min_length=1, max_length=100)
    difficulty: Difficulty
    interaction_mode: InteractionMode
    timer_minutes: int | None = Field(default=None, ge=1, le=240)
