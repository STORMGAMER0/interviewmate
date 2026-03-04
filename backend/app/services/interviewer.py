from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Sequence

from ..models import InterviewSession, InterviewStage, Message


class Interviewer(Protocol):
    def generate_reply(
        self,
        session: InterviewSession,
        messages: Sequence[Message],
        stage: InterviewStage | None,
    ) -> str:
        ...


_STAGE_PROMPTS = {
    "Requirements Gathering": "What are the core user journeys and expected scale?",
    "High-Level Design": "Outline the main components and data flow at a high level.",
    "Deep Dive": "Pick a critical component and walk through its design details.",
    "Scaling & Bottlenecks": "Where are the bottlenecks and how would you scale them?",
    "Trade-offs": "What trade-offs did you make and why?",
}


@dataclass(frozen=True)
class StubInterviewer:
    def generate_reply(
        self,
        session: InterviewSession,
        messages: Sequence[Message],
        stage: InterviewStage | None,
    ) -> str:
        stage_name = stage.stage_name if stage else "Requirements Gathering"
        prompt = _STAGE_PROMPTS.get(stage_name, "Can you go deeper on your approach?")
        last_user = next((m.content for m in reversed(messages) if m.role == "user"), None)
        if last_user:
            return f"[Stub] {stage_name}: Thanks for sharing. {prompt}"
        return f"[Stub] {stage_name}: {prompt}"


def get_interviewer() -> Interviewer:
    return StubInterviewer()
