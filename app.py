from flask import Flask, render_template, request, session
from anonymizer import anonymize_message
from ai_model import get_ai_response
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

conversations = {}


@app.route("/")
def home():
    if "conversation_id" not in session:
        session["conversation_id"] = secrets.token_urlsafe(16)

    conversation_id = session["conversation_id"]
    conversations.setdefault(conversation_id, [])
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    message = request.form.get("message", "")
    anonymized_message = anonymize_message(message)

    return render_template(
        "review.html",
        anonymized_message=anonymized_message
    )

@app.route("/send", methods=["POST"])
def send():
    approved_message = request.form.get("message", "")
    final_message = anonymize_message(approved_message)
    conversation_id = session.get("conversation_id")

    if not conversation_id:
        return "Please start a new conversation.", 400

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
