# Booking App API

A FastAPI backend covering 5 modules: **Register, Login, Booking, Payment, Enquiry** —
built to later deploy on AWS behind an ALB + Auto Scaling Group, backed by RDS PostgreSQL.

## Project structure

```
booking-app/
├── app/
│   ├── main.py           # FastAPI app entrypoint, wires up all routers
│   ├── config.py         # Loads settings from .env
│   ├── database.py       # SQLAlchemy engine/session setup
│   ├── models.py         # DB tables: User, Booking, Payment, Enquiry
│   ├── schemas.py        # Pydantic request/response models
│   ├── auth_utils.py     # Password hashing + JWT token logic
│   └── routers/
│       ├── auth.py       # POST /auth/register, POST /auth/login
│       ├── booking.py    # POST/GET /bookings  (requires login)
│       ├── payment.py    # POST/GET /payments  (requires login)
│       └── enquiry.py    # POST/GET /enquiries (public, no login needed)
├── requirements.txt
├── docker-compose.yml    # Spins up local PostgreSQL for dev
└── .env.example          # Copy to .env and fill in
```

## Local setup

### 1. Start local PostgreSQL (via Docker)

```bash
docker-compose up -d
```

This starts Postgres on `localhost:5432` with:
- user: `booking_user`
- password: `booking_pass`
- db: `booking_db`

> No Docker? Install PostgreSQL directly and create a matching database/user,
> then update `.env` accordingly.

### 2. Set up Python environment

```bash
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

The defaults in `.env.example` already match the `docker-compose.yml` credentials,
so no changes needed for local dev. Just make sure `SECRET_KEY` is set to something
(any string works for local testing).

### 4. Run the server

```bash
uvicorn app.main:app --reload
```

Visit **http://127.0.0.1:8000/docs** — FastAPI auto-generates interactive Swagger docs
where you can test every endpoint directly in the browser.

## Quick manual test flow

```bash
# 1. Register
curl -X POST http://127.0.0.1:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"pass123","full_name":"Test User"}'

# 2. Login (grab the access_token from the response)
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"pass123"}'

# 3. Create a booking (use the token from step 2)
curl -X POST http://127.0.0.1:8000/bookings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"item_name":"Deluxe Room","total_amount":150.0}'

# 4. Pay for it
curl -X POST http://127.0.0.1:8000/payments/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"booking_id":1,"amount":150.0}'

# 5. Public enquiry (no login needed)
curl -X POST http://127.0.0.1:8000/enquiries/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","message":"Any rooms available?"}'
```

## Endpoints summary

| Module   | Method | Path              | Auth required? |
|----------|--------|-------------------|-----------------|
| Register | POST   | /auth/register    | No |
| Login    | POST   | /auth/login       | No |
| Booking  | POST   | /bookings/        | Yes |
| Booking  | GET    | /bookings/        | Yes |
| Payment  | POST   | /payments/        | Yes |
| Enquiry  | POST   | /enquiries/       | No |
| Health   | GET    | /health           | No — this is what the AWS ALB will check later |

## What's next (AWS deployment path)

1. **RDS**: Swap `DATABASE_URL` in `.env` to point at an RDS PostgreSQL endpoint instead of local Docker
2. **EC2**: Deploy this app onto an EC2 instance (via GitHub Actions later)
3. **ALB**: Point the load balancer's health check at `/health`
4. **Auto Scaling**: Create an AMI from a working EC2 instance, then scale based on CPU
5. **IAM**: Lock down security groups so only the ALB can reach EC2, and only EC2 can reach RDS
