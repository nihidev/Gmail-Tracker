from fastapi import FastAPI
from fastapi.responses import Response
from sqlalchemy.orm import Session
from datetime import datetime
from database import Base, engine, SessionLocal
from models import Email
import base64

Base.metadata.create_all(bind=engine)

app = FastAPI()

TRANSPARENT_PIXEL = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO5Wn4sAAAAASUVORK5CYII="
)

@app.post("/create-email")
def create_email(recipient: str = "", subject: str = ""):
    db: Session = SessionLocal()

    email = Email(
        recipient=recipient,
        subject=subject,
        status="sent"
    )

    db.add(email)
    db.commit()
    db.refresh(email)

    return {
        "email_id": email.id
    }

@app.get("/o/{email_id}.png")
def track_open(email_id: str):
    db: Session = SessionLocal()

    email = db.query(Email).filter(Email.id == email_id).first()

    if email and email.status != "opened":
        email.status = "opened"
        email.opened_at = datetime.utcnow()
        db.commit()

    return Response(
        content=TRANSPARENT_PIXEL,
        media_type="image/png"
    )

@app.get("/emails")
def list_emails():
    db: Session = SessionLocal()

    emails = db.query(Email).all()

    return [
        {
            "id": e.id,
            "recipient": e.recipient,
            "subject": e.subject,
            "status": e.status,
            "sent_at": e.sent_at,
            "opened_at": e.opened_at
        }
        for e in emails
    ]