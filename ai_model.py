import requests

class AIResponseError(Exception):
    pass

def get_ai_response(messages):
    url = "http://localhost:11434/api/chat"

    if isinstance(messages, str):
        messages = [
            {"role": "user", "content": messages}
        ]

    data = {
        "model": "llama3",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=300
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.Timeout:
        raise AIResponseError(
            "The AI is taking too long to respond. Please try again."
        ) from None

    except requests.exceptions.ConnectionError:
        raise AIResponseError(
            "Unable to connect to Ollama. Please make sure Ollama is running."
        ) from None

    except requests.exceptions.RequestException:
        raise AIResponseError(
            "Something went wrong while contacting the AI. Please try again."
        ) from None

    except (ValueError, KeyError, TypeError):
        raise AIResponseError(
            "The AI returned an unexpected response. Please try again."
        ) from None