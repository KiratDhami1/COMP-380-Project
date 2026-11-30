import requests
from unittest.mock import patch, Mock
from ai_model import get_ai_response, AIResponseError
from app import app, conversations, proxy_maps, pending_messages

# test 1: AI timeout
with patch(
    "ai_model.requests.post",
    side_effect=requests.exceptions.Timeout
):
    try:
        get_ai_response("Hello")
        raise AssertionError("Expected AIResponseError")
    except AIResponseError as error:
        assert "taking too long" in str(error)

print("PASS: AI timeout handling")

# test 2: Ollama connection failure
with patch(
    "ai_model.requests.post",
    side_effect=requests.exceptions.ConnectionError
):
    try:
        get_ai_response("Hello")
        raise AssertionError("Expected AIResponseError")
    except AIResponseError as error:
        assert "Unable to connect" in str(error)

print("PASS: Ollama connection failure handling")

# test 3: Invalid AI response
mock_response = Mock()
mock_response.json.return_value = {}

with patch(
    "ai_model.requests.post",
    return_value=mock_response
):
    try:
        get_ai_response("Hello")
        raise AssertionError("Expected AIResponseError")
    except AIResponseError as error:
        assert "unexpected response" in str(error)

print("PASS: Invalid AI response handling")

# prepare Flask integration tests
app.config["TESTING"] = True

conversations.clear()
proxy_maps.clear()
pending_messages.clear()

with app.test_client() as client:
    client.get("/")

    with client.session_transaction() as session:
        conversation_id = session["conversation_id"]

    client.post("/review", data={
        "message": "My name is Bob."
    })

    approved_message = pending_messages[conversation_id]

    # test 4: Friendly error displayed
    with patch(
        "app.get_ai_response",
        side_effect=AIResponseError(
            "The AI is taking too long to respond. Please try again."
        )
    ):
        response = client.post("/send", data={
            "message": approved_message
        })

        assert response.status_code == 503
        assert b"The AI is taking too long" in response.data

    print("PASS: Friendly error message displayed")

    # test 5: History and pending message preserved
    assert conversations[conversation_id] == []
    assert pending_messages[conversation_id] == approved_message

    print("PASS: Conversation state preserved after failure")

    # test 6: Successful retry
    with patch(
        "app.get_ai_response",
        return_value="Hello James!"
    ):
        response = client.post("/send", data={
            "message": approved_message
        })

        assert response.status_code == 200

    print("PASS: Successful retry after failure")

    # test 7: No duplicate conversation messages
    history = conversations[conversation_id]

    assert len(history) == 2
    assert history[0]["content"] == approved_message
    assert history[1]["content"] == "Hello James!"
    assert conversation_id not in pending_messages

    print("PASS: No duplicate messages after retry")

print("\nTests passed: 7/7")