from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from app.api.auth import router as auth_router
from app.api.users import router as users_router

load_dotenv()

app = FastAPI(
    title="Interview Prep AI Backend",
    description="FastAPI service for interview question generation and AI feedback evaluation",
    version="1.0.0",
)

# CORS configuration
# in app/main.py
origins_str = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000")
origins = [origin.strip() for origin in origins_str.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)


@app.get("/")
def read_root():
    return {
        "status": "healthy",
        "service": "Interview Prep AI Backend",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
