from datetime import datetime

from pydantic import BaseModel, Field

from .enums import MessageRole


class MessageCreate(BaseModel):
    role: MessageRole
    content: str = Field(min_length=1)


class MessageOut(BaseModel):
    id: int
    role: MessageRole
    content: str
    created_at: datetime
    stage_id: int | None

    model_config = {"from_attributes": True}
