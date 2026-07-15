from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth_utils import get_current_user

router = APIRouter(prefix="/payments", tags=["Payment"])


@router.post("/", response_model=schemas.PaymentOut, status_code=201)
def create_payment(
    payment_in: schemas.PaymentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    booking = (
        db.query(models.Booking)
        .filter(models.Booking.id == payment_in.booking_id, models.Booking.user_id == current_user.id)
        .first()
    )
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.payment:
        raise HTTPException(status_code=400, detail="Payment already exists for this booking")

    # NOTE: this is a simulated payment. Plug in Stripe/Razorpay etc. here later.
    payment = models.Payment(
        booking_id=payment_in.booking_id,
        amount=payment_in.amount,
        provider_reference=payment_in.provider_reference,
        status="success",
    )
    db.add(payment)

    booking.status = "confirmed"

    db.commit()
    db.refresh(payment)
    return payment


@router.get("/{payment_id}", response_model=schemas.PaymentOut)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    payment = (
        db.query(models.Payment)
        .join(models.Booking)
        .filter(models.Payment.id == payment_id, models.Booking.user_id == current_user.id)
        .first()
    )
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment
