from flask import Flask, render_template, request, session
from anonymizer import anonymize_message
from ai_model import get_ai_response
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

conversations = {}
proxy_maps = {}
pending_messages = {}

@app.route("/")
def home():
    if "conversation_id" not in session:
        session["conversation_id"] = secrets.token_urlsafe(16)

    conversation_id = session["conversation_id"]
    conversations.setdefault(conversation_id, [])
    proxy_maps.setdefault(conversation_id, {})
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    message = request.form.get("message", "")
    conversation_id = session.get("conversation_id")

    if not conversation_id:
        return "Please start a new conversation.", 400

    proxy_map = proxy_maps.setdefault(conversation_id, {})

    anonymized_message = anonymize_message(
        message,
        mode="proxy",
        proxy_map=proxy_map
    )
    pending_messages[conversation_id] = anonymized_message

    return render_template(
        "review.html",
        anonymized_message=anonymized_message
    )

@app.route("/send", methods=["POST"])
def send():
    conversation_id = session.get("conversation_id")

    if not conversation_id:
        return "Please start a new conversation.", 400

    final_message = pending_messages.get(conversation_id)

    if final_message is None:
        return "No reviewed message available.", 400

    if request.form.get("message", "") != final_message:
        return "Message changed. Please review it again.", 400

    pending_messages.pop(conversation_id)
    history = conversations.setdefault(conversation_id, [])

    history.append({
        "role": "user",
        "content": final_message
    })
    ai_response = get_ai_response(history)

    history.append({
        "role": "assistant",
        "content": ai_response
    })

    return render_template(
        "result.html",
        conversation=history
    )
if __name__ == "__main__":
    app.run(debug=True)