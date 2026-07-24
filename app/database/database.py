import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print("DATABASE_URL =", DATABASE_URL)

engine = create_engine(DATABASE_URL)

try:
    conn = engine.connect()
    print(" Database Connected Successfully")
    conn.close()
except Exception as e:
    print("X DB Error:", e)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# FastAPI database session generator
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()