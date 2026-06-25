from pydantic import BaseModel
from datetime import date
from enum import Enum
from typing import Optional

class StatusEnum(str, Enum):
    applied = "Applied"
    interviewed = "Interviewed"
    offer = "Offer"
    rejected = "Rejected"

class ApplicationCreated(BaseModel):
    company: str
    role: str
    status: str
    date_applied: Optional[str] = None
    notes: Optional[str] = None
    link: Optional[str] = None

class ApplicationResponse(ApplicationCreate):
    id: int

    class Config:
        from_attributes = True

