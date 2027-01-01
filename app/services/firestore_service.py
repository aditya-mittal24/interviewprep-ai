from datetime import datetime, timezone
from typing import Optional, Dict, Any
from google.cloud.firestore_v1 import SERVER_TIMESTAMP
from app.core.firebase import db
from app.schemas.user import UserProfile, UserProfileUpdate, ResumeData
from app.schemas.user_metrics import UserMetrics, CategoryAverages
import logging

class FirestoreService:
    @staticmethod
    def _db():
        if db is None:
            raise RuntimeError("Firebase is not configured on the server")
        return db

    @staticmethod
    def _users_ref():
        return FirestoreService._db().collection("users")

    @staticmethod
    def _metrics_ref():
        return FirestoreService._db().collection("user_metrics")

    @classmethod
    def get_or_create_user(cls, claims: Dict[str, Any]) -> UserProfile:
        """
        Idempotent user fetch/creation:
        If user document exists in users/{uid}, returns it.
        If missing, initializes it with Firebase claims and empty resume.
        """
        uid = claims["uid"]
        doc_ref = cls._users_ref().document(uid)
        doc = doc_ref.get()

        now = datetime.now(timezone.utc)

        if doc.exists:
            data = doc.to_dict()
            return UserProfile(**data)

        # Create new user record
        new_user = UserProfile(
            uid=uid,
            email=claims.get("email", ""),
            displayName=claims.get("name") or claims.get("email", "").split("@")[0],
            photoURL=claims.get("picture"),
            targetRole=None,
            targetLevel=None,
            resume=ResumeData(),
            createdAt=now,
            updatedAt=now,
        )

        doc_ref.set(new_user.model_dump(mode="json"))
        logging.info(f"Initialized new user document in Firestore: {uid}")
        return new_user

    @classmethod
    def get_or_create_metrics(cls, uid: str) -> UserMetrics:
        """
        Idempotent metrics fetch/creation:
        Returns user_metrics/{uid} or initializes with zeroes.
        """
        doc_ref = cls._metrics_ref().document(uid)
        doc = doc_ref.get()

        now = datetime.now(timezone.utc)

        if doc.exists:
            data = doc.to_dict()
            return UserMetrics(**data)

        new_metrics = UserMetrics(
            uid=uid,
            totalSessions=0,
            totalSpokenMinutes=0.0,
            latestScore=None,
            previousScore=None,
            categoryAverages=CategoryAverages(),
            lowestCategory=None,
            percentile=None,
            updatedAt=now,
        )

        doc_ref.set(new_metrics.model_dump(mode="json"))
        logging.info(f"Initialized default user_metrics in Firestore: {uid}")
        return new_metrics

    @classmethod
    def update_user_profile(cls, uid: str, update_data: UserProfileUpdate) -> UserProfile:
        """
        Partially updates user profile fields (displayName, targetRole, targetLevel, resume).
        """
        doc_ref = cls._users_ref().document(uid)
        payload = update_data.model_dump(exclude_unset=True, mode="json")
        payload["updatedAt"] = datetime.now(timezone.utc).isoformat()

        doc_ref.set(payload, merge=True)
        updated_doc = doc_ref.get()
        return UserProfile(**updated_doc.to_dict())

    @classmethod
    def update_user_resume(cls, uid: str, resume: ResumeData) -> UserProfile:
        """
        Replaces user resume data and sets lastUpdated timestamp.
        """
        doc_ref = cls._users_ref().document(uid)
        now = datetime.now(timezone.utc)
        resume.lastUpdated = now

        payload = {
            "resume": resume.model_dump(mode="json"),
            "updatedAt": now.isoformat(),
        }

        doc_ref.set(payload, merge=True)
        updated_doc = doc_ref.get()
        return UserProfile(**updated_doc.to_dict())

    @classmethod
    def get_user_dashboard(cls, uid: str) -> Dict[str, Any]:
        """
        Convenience method to retrieve user profile and metrics together.
        """
        user_doc = cls._users_ref().document(uid).get()
        metrics_doc = cls._metrics_ref().document(uid).get()

        return {
            "user": user_doc.to_dict() if user_doc.exists else None,
            "metrics": metrics_doc.to_dict() if metrics_doc.exists else None,
        }
