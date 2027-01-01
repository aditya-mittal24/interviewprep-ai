from fastapi import APIRouter, Depends
from app.core.auth import get_current_user
from app.services.firestore_service import FirestoreService
from app.schemas.user import ResumeData

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/metrics")
async def get_my_metrics(current_user: dict = Depends(get_current_user)):
    metrics = FirestoreService.get_or_create_metrics(current_user["uid"])
    return metrics.model_dump(mode="json")

@router.put("/resume")
async def update_my_resume(
    resume: ResumeData,
    current_user: dict = Depends(get_current_user)
):
    """
    Stores structured education, experience, skills, and raw resume text.
    """
    updated_profile = FirestoreService.update_user_resume(
        uid=current_user["uid"],
        resume=resume
    )
    return {
        "status": "success",
        "resume": updated_profile.resume.model_dump(mode="json")
    }
