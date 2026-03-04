from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Sequence

from groq import Groq

from ..models import InterviewSession, InterviewStage, Message
from ..core.config import settings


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
class GroqInterviewer:
    client: Groq

    def generate_reply(
        self,
        session: InterviewSession,
        messages: Sequence[Message],
        stage: InterviewStage | None,
    ) -> str:
        try:
            stage_name = stage.stage_name if stage else "Requirements Gathering"
            system_prompt = (
                "You are a system design interviewer. Ask concise, targeted questions. "
                "Keep responses under 120 words. Focus on the current stage."
            )
            meta_prompt = (
                f"Topic: {session.topic}\n"
                f"Difficulty: {session.difficulty}\n"
                f"Stage: {stage_name}\n"
                f"Mode: {session.interaction_mode}\n"
            )

            convo = []
            for msg in messages[-20:]:
                role = msg.role if msg.role in {"user", "assistant", "system"} else "user"
                convo.append({"role": role, "content": msg.content})

            response = self.client.chat.completions.create(
                model=settings.groq_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "system", "content": meta_prompt},
                    *convo,
                ],
            )
            content = response.choices[0].message.content if response.choices else None
            if not content:
                return "Can you elaborate further on your approach?"
            return content.strip()
        except Exception:
            # Graceful fallback if the API is unavailable or misconfigured.
            return StubInterviewer().generate_reply(session, messages, stage)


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
    if settings.groq_api_key:
        return GroqInterviewer(Groq(api_key=settings.groq_api_key))
    return StubInterviewer()
