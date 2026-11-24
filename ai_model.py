import requests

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
    response = requests.post(url, json=data, timeout=120)
    response.raise_for_status()
    return response.json()["message"]["content"]
