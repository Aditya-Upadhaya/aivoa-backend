from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.complaint import Complaint


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/")
def get_analytics(
    db: Session = Depends(get_db)
):

    total = db.query(Complaint).count()

    high = db.query(Complaint).filter(
        Complaint.risk_level == "High"
    ).count()

    medium = db.query(Complaint).filter(
        Complaint.risk_level == "Medium"
    ).count()

    low = db.query(Complaint).filter(
        Complaint.risk_level == "Low"
    ).count()

    open_count = db.query(Complaint).filter(
        Complaint.status == "Open"
    ).count()

    resolved = db.query(Complaint).filter(
        Complaint.status == "Resolved"
    ).count()


    return {
        "total_complaints": total,
        "high_risk": high,
        "medium_risk": medium,
        "low_risk": low,
        "open": open_count,
        "resolved": resolved
    }