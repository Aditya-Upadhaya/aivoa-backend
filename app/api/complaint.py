from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.database.database import get_db
from app.models.complaint import Complaint
from app.schemas.complaint import ComplaintCreate
from app.langgraph.graph import graph
from app.utils.security import verify_token

router = APIRouter(
    prefix="/complaints",
    tags=["Complaints"]
)


# =====================================
# CREATE COMPLAINT
# =====================================

@router.post("/")
def create_complaint(
    data: ComplaintCreate,
    db: Session = Depends(get_db)
):

    # Run LangGraph
    result = graph.invoke({
        "complaint": data.complaint
    })

    print("\n========== LANGGRAPH OUTPUT ==========")
    print(result)
    print("======================================\n")

    # Generate Complaint ID
    count = db.query(Complaint).count() + 1
    complaint_id = f"CMP-{datetime.now().year}-{count:06d}"

    # Create Complaint
    complaint = Complaint(

        complaint_id=complaint_id,

        customer_name=data.customer_name,
        email=data.email,

        product_name=data.product_name,
        batch_number=data.batch_number,

        complaint=data.complaint,

        category=result.get("category"),
        risk_level=result.get("risk"),
        ai_summary=result.get("summary"),
        completeness=result.get("completeness"),
        capa=result.get("capa"),

        status="Open"
    )

    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    return {
        "message": "Complaint submitted successfully",
        "complaint_id": complaint.complaint_id,
        "status": complaint.status
    }


# =====================================
# TRACK COMPLAINT
# =====================================

@router.get("/track")
def track_complaint(
    complaint_id: str,
    email: str,
    db: Session = Depends(get_db)
):

    complaint = db.query(Complaint).filter(
        Complaint.complaint_id == complaint_id,
        Complaint.email == email
    ).first()

    if complaint is None:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    return {

        "complaint_id": complaint.complaint_id,

        "customer_name": complaint.customer_name,

        "email": complaint.email,

        "product_name": complaint.product_name,

        "category": complaint.category,

        "risk_level": complaint.risk_level,

        "summary": complaint.ai_summary,

        "completeness": complaint.completeness,

        "capa": complaint.capa,

        "status": complaint.status,

        "created_at": complaint.created_at
    }


# =====================================
# GET ALL COMPLAINTS (ADMIN)
# =====================================

@router.get("/")
def get_complaints(
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    return db.query(Complaint).all()


# =====================================
# GET SINGLE COMPLAINT
# =====================================

@router.get("/{id}")
def get_single_complaint(
    id: int,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    complaint = db.query(Complaint).filter(
        Complaint.id == id
    ).first()

    if complaint is None:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    return complaint


# =====================================
# UPDATE STATUS
# =====================================

@router.put("/{id}")
def update_status(
    id: int,
    status: str,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    complaint = db.query(Complaint).filter(
        Complaint.id == id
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


# =====================================
# DELETE COMPLAINT
# =====================================

@router.delete("/{id}")
def delete_complaint(
    id: int,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    complaint = db.query(Complaint).filter(
        Complaint.id == id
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