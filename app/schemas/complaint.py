from pydantic import BaseModel
from typing import Optional

class ComplaintCreate(BaseModel):
    customer_name: str
    email: str
    product_name: str
    batch_number: str
    complaint: str


class ComplaintResponse(ComplaintCreate):
    id: int
    risk_level: Optional[str]
    ai_summary: Optional[str]
    status: str

    class Config:
        from_attributes = True