# InterviewPrep AI Backend

FastAPI backend service powering the adaptive mock interview platform. Handles real-time speech evaluation, question follow-up generation, and Firebase Admin Bearer token verification.

---

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
- **Server**: [Uvicorn](https://www.uvicorn.org/) with reload
- **Auth**: [Firebase Admin SDK](https://firebase.google.com/docs/admin/setup) (JWT Bearer Token verification)
- **AI Models**: Google Gemini 2.0 via Google Generative AI SDK

---

## Getting Started

### 1. Prerequisites
- Python 3.11+ installed
- Firebase service account private key

### 2. Setup Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Environment Variables
Copy `.env.example` to `.env` and provide your secrets:
```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `FIREBASE_PROJECT_ID` | Your Firebase Project ID (e.g. `interviewprep-9ea2d`) |
| `FIREBASE_CLIENT_EMAIL` | Service account client email |
| `FIREBASE_PRIVATE_KEY` | Service account private RSA key |
| `GOOGLE_GENERATIVE_AI_API_KEY` | Gemini API Key |
| `CORS_ORIGINS` | Allowed origins (e.g. `http://localhost:5173,http://localhost:3000`) |

### 4. Running the Dev Server
```bash
python run.py
```
Or directly with uvicorn:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Interactive API documentation will be available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## API Endpoints

- `GET /health` — Service health check
- `GET /api/auth/me` — Protected endpoint; validates `Authorization: Bearer <token>` and returns user claims (`uid`, `email`, `name`).
