from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend import models
from backend.schemas import ApplicationCreate, ApplicationResponse
from backend.auth_utils import get_current_user
from typing import List

router = APIRouter()

@router.get("/applications", response_model=List[ApplicationResponse])
def get_applications(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    applications = db.query(models.Application).filter(models.Application.user_id == current_user.id).all()
    return applications

@router.get("/applications/status")
def get_status(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    total = db.query(models.Application).filter(models.Application.user_id == current_user.id).count()
    applied = db.query(models.Application).filter(models.Application.user_id == current_user.id, models.Application.status == "applied").count()
    interviewed = db.query(models.Application).filter(models.Application.user_id == current_user.id, models.Application.status == "interviewed").count()
    offer = db.query(models.Application).filter(models.Application.user_id == current_user.id, models.Application.status == "offer").count()
    rejected = db.query(models.Application).filter(models.Application.user_id == current_user.id, models.Application.status == "rejected").count()
    return {
        "total": total,
        "applied": applied,
        "interviewed": interviewed,
        "offer": offer,
        "rejected": rejected
    }

@router.post("/applications", response_model=ApplicationResponse)
def create_application(application: ApplicationCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_application = models.Application(**application.model_dump(), user_id=current_user.id)
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

@router.put("/applications/{application_id}", response_model=ApplicationResponse)
def update_application(application_id: int, updated: ApplicationCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    application = db.query(models.Application).filter(models.Application.id == application_id, models.Application.user_id == current_user.id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    for key, value in updated.model_dump().items():
        setattr(application, key, value)
    db.commit()
    db.refresh(application)
    return application

@router.delete("/applications/{application_id}")
def delete_application(application_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    application = db.query(models.Application).filter(models.Application.id == application_id, models.Application.user_id == current_user.id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(application)
    db.commit()
    return {"message": "Application deleted"}