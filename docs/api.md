# API (Draft)

## Auth
- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`

## Interview Sessions

### Create session
`POST /sessions`
Body:
```json
{
  "topic": "messaging",
  "difficulty": "mid",
  "interaction_mode": "text",
  "timer_minutes": 45
}
```
Response:
```json
{
  "id": 123,
  "status": "in_progress",
  "started_at": "2026-02-28T00:00:00Z"
}
```

### List sessions
`GET /sessions`
Query:
- `status` (optional)
Response: array of sessions (summary)

### Get session details
`GET /sessions/{id}`
Includes stages and messages.

### Append message (user input)
`POST /sessions/{id}/messages`
Body:
```json
{
  "role": "user",
  "content": "..."
}
```
Response: created message + optional assistant reply

### Advance stage (system)
`POST /sessions/{id}/advance`
Response: new stage info

### Complete session
`POST /sessions/{id}/complete`
Response: feedback report

## Reports
`GET /sessions/{id}/report`
