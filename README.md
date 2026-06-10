# 🤖 AI Chatbot — Web App

A web-based chatbot powered by Gemini, built with Python + Flask. Share it with friends via a link!

---

## Project Structure
```
chatbot-web/
├── app.py              ← Flask backend
├── requirements.txt    ← Dependencies
├── templates/
│   └── index.html      ← Chat UI
└── README.md
```

---

## Run Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Gemini API key
```bash
# Mac/Linux
export GEMINI_API_KEY="your-key-here"

# Windows
set GEMINI_API_KEY=your-key-here
```

### 3. Start the server
```bash
python app.py
```
Open http://localhost:5000 in your browser.

---

## 🌐 Deploy & Share (Free Options)

### Option A: Render.com (Recommended — easiest)
1. Push this folder to a GitHub repo
2. Go to https://render.com → New → Web Service
3. Connect your repo
4. Set environment variable: `GEMINI_API_KEY = your-key`
5. Start command: `gunicorn app:app`
6. Deploy → get a public URL like `https://my-chatbot.onrender.com`
7. Share that link with friends! ✅

### Option B: Railway.app
1. Go to https://railway.app → New Project → Deploy from GitHub
2. Add `GEMINI_API_KEY` in Variables
3. Railway auto-detects Python; start command: `gunicorn app:app`
4. Get a public URL to share

### Option C: Ngrok (temporary, for quick testing)
```bash
# Run the app locally first, then in another terminal:
ngrok http 5000
# Share the https://xxxx.ngrok.io URL with friends
```

---

## Customization

Change the bot's personality in `app.py`:
```python
SYSTEM_PROMPT = "You are a Python coding tutor. Help beginners learn Python step by step."
```
