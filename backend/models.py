from sqlalchemy import Column, Integer, String, Date, Text, Enum
from sqlalchemy.sql import func
from backend.database import Base
import enum

class StatusEnum(enum.Enum):
    applied = "applied"
    interviewed = "interviewed"
    offer = "offer"
    rejected = "rejected"

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, nullable=False)
    role = Column(String, nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.applied)
    date_applied = Column(Date, server_default=func.now())
    notes = Column(Text, nullable=True)
    link = Column(String, nullable=True)