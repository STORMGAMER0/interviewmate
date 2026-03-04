from datetime import datetime

from pydantic import BaseModel


class ReportOut(BaseModel):
    id: int
    session_id: int
    summary: str
    strengths: list[str]
    improvements: list[str]
    scores: dict[str, int]
    created_at: datetime

    model_config = {"from_attributes": True}
