def _register(client, email: str, password: str) -> dict:
    resp = client.post("/users", json={"email": email, "password": password})
    assert resp.status_code == 201, resp.text
    return resp.json()


def _login(client, email: str, password: str) -> str:
    resp = client.post("/auth/login", json={"email": email, "password": password})
    assert resp.status_code == 200, resp.text
    return resp.json()["access_token"]


def _auth_headers(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def test_full_session_flow(client):
    email = "test@example.com"
    password = "Pass1234!"

    user = _register(client, email, password)
    token = _login(client, email, password)

    session_resp = client.post(
        "/sessions",
        json={
            "topic": "Design a URL shortener",
            "difficulty": "mid",
            "interaction_mode": "text",
            "timer_minutes": 30,
        },
        headers=_auth_headers(token),
    )
    assert session_resp.status_code == 201, session_resp.text
    session_id = session_resp.json()["id"]

    msg_resp = client.post(
        f"/sessions/{session_id}/messages",
        json={"role": "user", "content": "We need low latency and high write throughput."},
        headers=_auth_headers(token),
    )
    assert msg_resp.status_code == 201, msg_resp.text

    reply_resp = client.post(
        f"/sessions/{session_id}/reply",
        headers=_auth_headers(token),
    )
    assert reply_resp.status_code == 201, reply_resp.text
    assert reply_resp.json()["role"] == "assistant"

    advance_resp = client.post(
        f"/sessions/{session_id}/advance",
        headers=_auth_headers(token),
    )
    assert advance_resp.status_code == 200, advance_resp.text

    complete_resp = client.post(
        f"/sessions/{session_id}/complete",
        headers=_auth_headers(token),
    )
    assert complete_resp.status_code == 200, complete_resp.text
    report = complete_resp.json()
    assert report["session_id"] == session_id
    assert report["scores"]

