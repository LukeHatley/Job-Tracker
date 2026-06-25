from fastapi import FastAPI
from backend.database import engine
from backend import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Tracker API is running"}