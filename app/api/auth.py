# app/api/auth.py
from fastapi import APIRouter, Depends
from app.core.auth import get_current_user
from app.services.firestore_service import FirestoreService
from app.schemas.user import UserProfile, UserProfileUpdate

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.get("/me")
async def get_my_profile(current_user: dict = Depends(get_current_user)):
    """
    Idempotent profile endpoint:
    Verifies Bearer token, syncs user and metrics in Firestore, and returns combined state.
    """
    user_profile = FirestoreService.get_or_create_user(current_user)
    user_metrics = FirestoreService.get_or_create_metrics(current_user["uid"])
    
    return {
        "user": user_profile.model_dump(mode="json"),
        "metrics": user_metrics.model_dump(mode="json"),
    }

@router.patch("/me")
async def update_my_profile(
    update_data: UserProfileUpdate,
    current_user: dict = Depends(get_current_user)
):
    """
    Updates optional settings (displayName, targetRole, targetLevel, resume).
    """
    updated_profile = FirestoreService.update_user_profile(
        uid=current_user["uid"],
        update_data=update_data
    )
    return updated_profile.model_dump(mode="json")
