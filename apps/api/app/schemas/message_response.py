from datetime import datetime

from pydantic import BaseModel

from .enums import MessageRole


class MessageOut(BaseModel):
    id: int
    role: MessageRole
    content: str
    created_at: datetime
    stage_id: int | None

    model_config = {"from_attributes": True}
