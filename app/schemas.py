from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


# ---------- Auth (Login / Register) ----------

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Booking ----------

class BookingCreate(BaseModel):
    item_name: str
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    total_amount: float


class BookingOut(BaseModel):
    id: int
    item_name: str
    check_in: Optional[datetime]
    check_out: Optional[datetime]
    status: str
    total_amount: float
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Payment ----------

class PaymentCreate(BaseModel):
    booking_id: int
    amount: float
    provider_reference: Optional[str] = None


class PaymentOut(BaseModel):
    id: int
    booking_id: int
    amount: float
    status: str
    provider_reference: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Enquiry ----------

class EnquiryCreate(BaseModel):
    name: str
    email: EmailStr
    message: str


class EnquiryOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    message: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
