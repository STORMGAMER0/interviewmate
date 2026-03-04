from enum import Enum


class Difficulty(str, Enum):
    junior = "junior"
    mid = "mid"
    senior = "senior"


class InteractionMode(str, Enum):
    text = "text"
    voice_to_text = "voice_to_text"
    full_voice = "full_voice"


class SessionStatus(str, Enum):
    in_progress = "in_progress"
    completed = "completed"
    abandoned = "abandoned"


class MessageRole(str, Enum):
    user = "user"
    assistant = "assistant"
    system = "system"
