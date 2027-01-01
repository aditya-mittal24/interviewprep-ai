from pydantic import BaseModel, Field
from typing import Dict, Optional
from datetime import datetime

class CategoryAverages(BaseModel):
    system_depth: float = 0.0
    trade_offs: float = 0.0
    communication: float = 0.0
    resilience: float = 0.0

class UserMetrics(BaseModel):
    uid: str
    totalSessions: int = 0
    totalSpokenMinutes: float = 0.0
    latestScore: Optional[int] = None
    previousScore: Optional[int] = None
    categoryAverages: CategoryAverages = Field(default_factory=CategoryAverages)
    lowestCategory: Optional[str] = None
    percentile: Optional[int] = None
    updatedAt: datetime
