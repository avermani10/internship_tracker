from datetime import datetime
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Internship Application Tracker")

origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/applications", response_model=list[schemas.ApplicationResponse])
def list_applications(db: Session = Depends(get_db)):
    return db.query(models.Application).order_by(models.Application.created_at.desc()).all()

@app.post("/applications", response_model=schemas.ApplicationResponse, status_code=201)
def create_application(application: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    db_application = models.Application(
        company=application.company.strip(),
        role=application.role.strip(),
        status=application.status.value,
        deadline=application.deadline.strip() if application.deadline else None,
        location=application.location.strip() if application.location else None,
        notes=application.notes.strip() if application.notes else None,
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

@app.put("/applications/{application_id}", response_model=schemas.ApplicationResponse)
def update_application(application_id: int, application: schemas.ApplicationUpdate, db: Session = Depends(get_db)):
    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail=f"Application with id {application_id} not found")

    if application.company is not None:
        db_application.company = application.company.strip()
    if application.role is not None:
        db_application.role = application.role.strip()
    if application.status is not None:
        db_application.status = application.status.value
    if application.deadline is not None:
        db_application.deadline = application.deadline.strip()
    if application.location is not None:
        db_application.location = application.location.strip()
    if application.notes is not None:
        db_application.notes = application.notes.strip()

    db.commit()
    db.refresh(db_application)
    return db_application

@app.delete("/applications/{application_id}")
def delete_application(application_id: int, db: Session = Depends(get_db)):
    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail=f"Application with id {application_id} not found")

    db.delete(db_application)
    db.commit()
    return {"message": "Application deleted"}
