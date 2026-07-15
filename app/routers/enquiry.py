from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/enquiries", tags=["Enquiry"])


@router.post("/", response_model=schemas.EnquiryOut, status_code=201)
def create_enquiry(enquiry_in: schemas.EnquiryCreate, db: Session = Depends(get_db)):
    """Public endpoint — no login required, so guests can ask questions too."""
    enquiry = models.Enquiry(**enquiry_in.model_dump())
    db.add(enquiry)
    db.commit()
    db.refresh(enquiry)
    return enquiry


@router.get("/", response_model=List[schemas.EnquiryOut])
def list_enquiries(db: Session = Depends(get_db)):
    return db.query(models.Enquiry).all()
