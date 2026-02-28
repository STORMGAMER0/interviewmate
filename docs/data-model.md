# Data Model (Draft)

## Core Entities

### User
- `id` (pk)
- `email` (unique)
- `hashed_password`
- `created_at`

### InterviewSession
- `id` (pk)
- `user_id` (fk -> User)
- `topic` (enum/string)
- `difficulty` (enum: junior|mid|senior)
- `interaction_mode` (enum: text|voice_to_text|full_voice)
- `timer_minutes` (int, nullable)
- `status` (enum: in_progress|completed|abandoned)
- `started_at` (timestamp)
- `completed_at` (timestamp, nullable)
- `overall_score` (int, nullable)

### InterviewStage
- `id` (pk)
- `session_id` (fk -> InterviewSession)
- `stage_index` (int, 1..5)
- `stage_name` (string)
- `score` (int, nullable)
- `started_at`
- `completed_at` (nullable)

### Message
- `id` (pk)
- `session_id` (fk -> InterviewSession)
- `stage_id` (fk -> InterviewStage, nullable)
- `role` (enum: user|assistant|system)
- `content` (text)
- `created_at`

### FeedbackReport
- `id` (pk)
- `session_id` (fk -> InterviewSession)
- `summary` (text)
- `strengths` (text array or JSON)
- `improvements` (text array or JSON)
- `scores` (JSON by stage)
- `created_at`

## Notes
- `Message` can be the canonical transcript store.
- `FeedbackReport` can be generated once at completion.
- Topics should be normalized in a lookup table later if needed.
