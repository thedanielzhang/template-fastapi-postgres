import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from dotenv import load_dotenv

load_dotenv()

from app.database import get_db, init_db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN", "http://localhost:1234")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/health")
def health_check():
    """Health check endpoint for Railway/container orchestration."""
    return {"ok": True}


@app.get("/")
def read_root(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT content FROM sample_messages LIMIT 1"))
    row = result.fetchone()
    return {"message": row[0] if row else "No message found"}
