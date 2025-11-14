from sqlalchemy.orm import Session
from . import models, schemas

def get_patient_by_email(db: Session, email: str):
    return db.query(models.Patient).filter(models.Patient.emailid == email).first()

def create_patient(db: Session, payload: schemas.PatientSignupRequest):
    patient = models.Patient(
        name=payload.name,
        emailid=payload.emailid,
        passwd=payload.passwd,  # raw password stored
        role=payload.role or "patient"
    )
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient
