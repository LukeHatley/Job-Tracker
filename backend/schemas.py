from pydantic import BaseModel
from datetime import date
from enum import Enum
from typing import Optional

class StatusEnum(str, Enum):
    applied = "applied"
    interviewed = "interviewed"
    offer = "offer"
    rejected = "rejected"

class ApplicationCreate(BaseModel):
    company: str
    role: str
    status: StatusEnum = StatusEnum.applied
    date_applied: Optional[date] = None
    notes: Optional[str] = None
    link: Optional[str] = None

class ApplicationResponse(ApplicationCreate):
    id: int

    class Config:
        from_attributes = True

