from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database.database import Base


class Complaint(Base):

    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    complaint_id = Column(String, unique=True, index=True)

    customer_name = Column(String)
    email = Column(String)

    product_name = Column(String)
    batch_number = Column(String)

    complaint = Column(Text)

    category = Column(String)
    risk_level = Column(String)

    ai_summary = Column(Text)
    completeness = Column(String)
    capa = Column(Text)

    status = Column(String, default="Open")

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )