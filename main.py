from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import Base, engine
from app.models.complaint import Complaint
from app.models.user import User

from app.api.complaint import router as complaint_router
from app.api.auth import router as auth_router
from app.api.analytics import router as analytics_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AIVOA Complaint Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(complaint_router)
app.include_router(auth_router)
app.include_router(analytics_router)

@app.get("/")
def home():
    return {"message": "Backend Running"}