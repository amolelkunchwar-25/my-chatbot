import os
import requests
from flask import Flask, render_template, request, jsonify, session
from datetime import timedelta

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "change-this-in-production-xyz123")
app.permanent_session_lifetime = timedelta(hours=24)

MODEL = "gemini-2.5-flash"
SYSTEM_PROMPT = "You are a friendly and helpful AI assistant. You answer questions clearly and concisely. If you don't know something, you say so honestly."

def get_api_key():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    return api_key

@app.route("/")
def index():
    session.permanent = True
    if "history" not in session:
        session["history"] = []
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    try:
        api_key = get_api_key()
    except ValueError as e:
        return jsonify({"error": str(e)}), 500

    history = session.get("history", [])
    history.append({"role": "user", "parts": [{"text": user_message}]})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={api_key}"
    payload = {
        "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": history
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        if response.status_code != 200:
            return jsonify({"error": f"API Error {response.status_code}: {response.text}"}), 500

        reply = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        history.append({"role": "model", "parts": [{"text": reply}]})
        session["history"] = history
        session.modified = True
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/reset", methods=["POST"])
def reset():
    session["history"] = []
    session.modified = True
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
