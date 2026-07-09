from fastapi import FastAPI
from backend.database import engine
from backend import models
from backend.routes import applications, auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Tracker API is running"}

app.include_router(applications.router)
app.include_router(auth.router)