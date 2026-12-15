from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import EntryDB
from schemas import EntryRead, EntryCreate
from database import get_db
from services import to_minutes

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.get("/health")
def health():
    return {"status": "ok"}

#_____________________________________

@app.get("/entries", response_model=list[EntryRead])
def get_entries(db: Session = Depends(get_db),category: str | None = None):
    stmt = select(EntryDB).order_by(EntryDB.created_at.desc())
    if category is not None:
        stmt = stmt.where(EntryDB.category == category)
    return db.scalars(stmt).all()



@app.post("/entries", response_model=EntryRead, status_code=201)
def create_entry(data: EntryCreate, db: Session = Depends(get_db)):
    value, unit = to_minutes(data.value, data.unit)
    entry = EntryDB(category=data.category, value=value, unit=unit)
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry