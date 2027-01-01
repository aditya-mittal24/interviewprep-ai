from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

class EducationEntry(BaseModel):
    institution: str = Field(..., description="College or University name")
    degree: Optional[str] = None
    graduationYear: Optional[str] = None

class ExperienceEntry(BaseModel):
    company: str
    role: str
    duration: Optional[str] = None
    description: Optional[str] = None
    technologies: List[str] = Field(default_factory=list)

class ResumeData(BaseModel):
    education: List[EducationEntry] = Field(default_factory=list)
    experience: List[ExperienceEntry] = Field(default_factory=list)
    skills: List[str] = Field(default_factory=list)
    rawText: Optional[str] = None
    lastUpdated: Optional[datetime] = None

class UserProfile(BaseModel):
    uid: str
    email: EmailStr
    displayName: Optional[str] = None
    photoURL: Optional[str] = None
    targetRole: Optional[str] = None      # Optional
    targetLevel: Optional[str] = None     # Optional (e.g. L4, L5, L6, L7)
    resume: ResumeData = Field(default_factory=ResumeData)
    createdAt: datetime
    updatedAt: datetime

class UserProfileUpdate(BaseModel):
    displayName: Optional[str] = None
    targetRole: Optional[str] = None
    targetLevel: Optional[str] = None
    resume: Optional[ResumeData] = None
