from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    customer_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)

    product_name = Column(String(100), nullable=False)
    batch_number = Column(String(100), nullable=False)

    complaint = Column(Text, nullable=False)

    category = Column(String(100), nullable=True)
    risk_level = Column(String(50), default="Pending")
    status = Column(String(50), default="Open")

    ai_summary = Column(Text, nullable=True)

    # NEW FIELDS
    completeness = Column(Text, nullable=True)
    capa = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())