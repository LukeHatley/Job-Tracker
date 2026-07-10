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

class UserCreate(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    created_at: Optional[date] = None

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class ApplicationResponse(ApplicationCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True