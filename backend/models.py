from sqlalchemy import Column, String, DateTime
from database import Base
from datetime import datetime
import uuid

class Email(Base):
    __tablename__ = "emails"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    recipient = Column(String)
    subject = Column(String)
    status = Column(String, default="sent")
    sent_at = Column(DateTime, default=datetime.utcnow)
    opened_at = Column(DateTime, nullable=True)