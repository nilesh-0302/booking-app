from fastapi import FastAPI

from app.database import Base, engine
from app.routers import auth, booking, payment, enquiry

# Creates tables if they don't exist yet (fine for dev; use Alembic migrations in production)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Booking App API", version="1.0.0")

app.include_router(auth.router)
app.include_router(booking.router)
app.include_router(payment.router)
app.include_router(enquiry.router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Booking App API is running"}


@app.get("/health", tags=["Health"])
def health_check():
    """This is the endpoint the ALB will hit later to check if this instance is alive."""
    return {"status": "healthy"}
