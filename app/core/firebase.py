import logging
import os

import firebase_admin
from dotenv import load_dotenv
from firebase_admin import credentials, firestore

load_dotenv()

logger = logging.getLogger(__name__)


def initialize_firebase() -> bool:
    """Initialise Firebase Admin if service-account env vars are present.

    Returns False (instead of crashing at import time) when configuration is
    missing, so health checks still work and protected routes can report a
    clear configuration error.
    """
    if firebase_admin._apps:
        return True
    project_id = os.getenv("FIREBASE_PROJECT_ID")
    client_email = os.getenv("FIREBASE_CLIENT_EMAIL")
    private_key = os.getenv("FIREBASE_PRIVATE_KEY", "").replace("\\n", "\n")
    if not (project_id and client_email and private_key):
        logger.warning("Firebase Admin env vars are not fully configured")
        return False
    cred = credentials.Certificate(
        {
            "type": "service_account",
            "project_id": project_id,
            "private_key": private_key,
            "client_email": client_email,
            "token_uri": "https://oauth2.googleapis.com/token",
        }
    )
    firebase_admin.initialize_app(cred)
    return True


FIREBASE_CONFIGURED = initialize_firebase()
db = firestore.client() if FIREBASE_CONFIGURED else None
