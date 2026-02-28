from pydantic import BaseModel, Field

from .enums import MessageRole


class MessageCreate(BaseModel):
    role: MessageRole
    content: str = Field(min_length=1)
