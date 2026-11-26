from unittest.mock import patch
from app import app, conversations, proxy_maps, pending_messages

app.config["TESTING"] = True

# reset test data
conversations.clear()
proxy_maps.clear()
pending_messages.clear()

with app.test_client() as client:
    client.get("/")

    with client.session_transaction() as session:
        conversation_id = session["conversation_id"]

    with patch("app.get_ai_response", return_value="Test response") as mock_ai:

        # test 1: Reject unreviewed messages
        response = client.post("/send", data={
            "message": "My name is Bob."
        })

        assert response.status_code == 400
        mock_ai.assert_not_called()
        print("PASS: Unreviewed message rejected")

        # test 2: Review original personal information
        response = client.post("/review", data={
            "message": "My name is Bob."
        })

        assert response.status_code == 200
        assert pending_messages[conversation_id] == "My name is James."
        mock_ai.assert_not_called()
        print("PASS: Proxy replacement before approval")

        # test 3: Reject modified review messages
        response = client.post("/send", data={
            "message": "My name is Bob."
        })

        assert response.status_code == 400
        mock_ai.assert_not_called()
        print("PASS: Modified message rejected")

        # test 4: Send exact approved message
        response = client.post("/send", data={
            "message": "My name is James."
        })

        assert response.status_code == 200
        mock_ai.assert_called_once()
        assert conversations[conversation_id][0]["content"] == "My name is James."
        print("PASS: Exact approved message sent")

        # test 5: Prevent future-message proxy collisions
        response = client.post("/review", data={
            "message": "My coworker's real name is James. He works with Bob."
        })

        expected = "My coworker's real name is Emily. He works with James."

        assert response.status_code == 200
        assert pending_messages[conversation_id] == expected
        print("PASS: Future-message collision handling")

        # test 6: Prevent duplicate submission
        response = client.post("/send", data={
            "message": expected
        })

        assert response.status_code == 200

        response = client.post("/send", data={
            "message": expected
        })

        assert response.status_code == 400
        assert mock_ai.call_count == 2
        print("PASS: Duplicate submission rejected")

print("\nTests passed: 6/6")