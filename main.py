"""Vercel FastAPI entrypoint (framework preset expects a root module)."""

from app.main import app

__all__ = ["app"]
