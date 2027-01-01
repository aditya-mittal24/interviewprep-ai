import os
import sys

# Vercel Python entrypoint: expose the FastAPI ASGI app.
root_dir = os.path.dirname(os.path.dirname(__file__))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from app.main import app  # noqa: E402,F401
