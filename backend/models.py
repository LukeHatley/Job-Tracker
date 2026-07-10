from sqlalchemy import Column, Integer, String, Date, Text, Enum
from sqlalchemy.sql import func
from sqlalchemy import Column, Integer, String, Date, Text, Enum, ForeignKey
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
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    company = Column(String, nullable=False)
    role = Column(String, nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.applied)
    date_applied = Column(Date, server_default=func.now())
    notes = Column(Text, nullable=True)
    link = Column(String, nullable=True)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key = True, index = True)
    email = Column(String, unique= True, nullable= False)
    hashed_password = Column(String, nullable= False)
    created_at = Column(Date, server_default=func.now())