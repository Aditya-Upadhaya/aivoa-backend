from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.complaint import Complaint
from app.schemas.complaint import ComplaintCreate
from app.services.ai_service import analyze_complaint
from app.utils.security import verify_token

router = APIRouter(
    prefix="/complaints",
    tags=["Complaints"]
)


@router.post("/")
def create_complaint(
    data: ComplaintCreate,
    db: Session = Depends(get_db)
):
    # AI Analysis
    ai_result = analyze_complaint(data.complaint)

    complaint = Complaint(
        customer_name=data.customer_name,
        email=data.email,
        product_name=data.product_name,
        batch_number=data.batch_number,
        complaint=data.complaint,

        category=ai_result["category"],
risk_level=ai_result["risk_level"],
ai_summary=ai_result["summary"],
        status="Open"
    )

    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    return complaint


@router.get("/")
def get_complaints(
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):
    return db.query(Complaint).all()


@router.get("/{complaint_id}")
def get_complaint(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    complaint = db.query(Complaint).filter(
        Complaint.id == complaint_id
    ).first()

    if complaint is None:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    return complaint


@router.put("/{complaint_id}")
def update_complaint_status(
    complaint_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    complaint = db.query(Complaint).filter(
        Complaint.id == complaint_id
    ).first()

    if complaint is None:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    complaint.status = status

    db.commit()
    db.refresh(complaint)

    return {
        "message": "Status updated successfully",
        "status": complaint.status
    }


@router.delete("/{complaint_id}")
def delete_complaint(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    complaint = db.query(Complaint).filter(
        Complaint.id == complaint_id
    ).first()

    if complaint is None:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    db.delete(complaint)
    db.commit()

    return {
        "message": "Complaint deleted successfully"
    }