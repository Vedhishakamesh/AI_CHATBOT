import os
import threading
import uuid

from flask import Flask, jsonify, render_template, request, session

import conversations


app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv(
    "FLASK_SECRET_KEY",
    os.urandom(32)
)

chat_sessions = {}
chat_sessions_lock = threading.Lock()


# Generate unique chat session ID
def get_chat_session_id():

    session_id = session.get("chat_session_id")

    if not session_id:
        session_id = str(uuid.uuid4())
        session["chat_session_id"] = session_id

    return session_id


# Create or retrieve Gemini chat session
def get_or_create_chat(session_id):

    with chat_sessions_lock:

        chat = chat_sessions.get(session_id)

        if chat is None:
            chat = conversations.create_chat()
            chat_sessions[session_id] = chat

        return chat


# Homepage
@app.get("/")
def index():

    get_chat_session_id()

    return render_template("index.html")
# Report Cybercrime Page
@app.get("/report")
def report():
    return render_template("report.html")


# Cyber Safety Centre
@app.get("/safety")
def safety():
    return render_template("safety.html")


# Cybersecurity knowledge quiz
@app.get("/quiz")
def quiz():
    return render_template("quiz.html")


# Fake profile awareness guide
@app.get("/profiles")
def profile_awareness():
    return render_template("profile_awareness.html")


# User profile and security settings
@app.get("/settings")
def settings():
    return render_template("settings.html")


# Emergency Assistance
@app.get("/emergency")
def emergency():
    return render_template("emergency.html")


# Evidence Preservation Guide
@app.get("/evidence")
def evidence():
    return render_template("evidence.html")


# Personal digital safety checklist
@app.get("/check")
def safety_check():
    return render_template("check.html")


# Scam and suspicious message detector
@app.get("/scam")
def scam_check():
    return render_template("scam.html")


# Trusted support and resources
@app.get("/support")
def support():
    return render_template("support.html")


# Chat endpoint
@app.post("/chat")
def chat():

    data = request.get_json(silent=True) or {}

    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():

        return jsonify({
            "error": "Please enter a message."
        }), 400

    message = message.strip()

    session_id = get_chat_session_id()

    try:

        gemini_chat = get_or_create_chat(session_id)

        reply = conversations.send_message(
            gemini_chat,
            message
        )

        return jsonify({
            "reply": reply
        })

    except RuntimeError as error:

        print("RUNTIME ERROR:", repr(error), flush=True)

        return jsonify({
            "error": str(error)
        }), 500

    except Exception as error:

        print("GEMINI ERROR:", repr(error), flush=True)

        app.logger.exception(
            "Gemini chat request failed"
        )

        return jsonify({
            "error": "The chatbot could not generate a response."
        }), 502


# Clear conversation
@app.post("/clear")
def clear_chat():

    session_id = get_chat_session_id()

    with chat_sessions_lock:

        chat_sessions.pop(session_id, None)

        try:

            chat_sessions[session_id] = conversations.create_chat()

        except Exception as error:

            print("CLEAR CHAT ERROR:", repr(error), flush=True)

            chat_sessions.pop(session_id, None)

            return jsonify({
                "error": "Could not clear the conversation."
            }), 500

    return jsonify({
        "cleared": True
    })


# Run Flask application
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "").lower() == "true"
    )
