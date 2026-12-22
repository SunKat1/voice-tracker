from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import EntryDB
from schemas import EntryRead, EntryCreate, Parse
from database import get_db
from services import to_minutes
from ai import parse_phrase
from google.genai import errors
from pydantic import ValidationError
from crud import get_categories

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

@app.post("/ai_entries", response_model=list[EntryRead], status_code=201)
def ai_entries(data: Parse, db: Session = Depends(get_db)):
    categories = get_categories(db)
    try:
        model_response = parse_phrase(data.text, categories)
    except errors.APIError as e:
        print(e)
        raise HTTPException(status_code=502, detail="Model is not available right now, try again later")
    except ValidationError as e:
        print(e)
        raise HTTPException(status_code=502, detail="Model returned unprocessable answer")
    entries_created = []
    for entry in model_response:
        value, unit = to_minutes(entry.value, entry.unit)
        parsed_entry = EntryDB(category=entry.category, value=value, unit=unit)
        entries_created.append(parsed_entry)
        db.add(parsed_entry)

    db.commit()
    for new_entry in entries_created:
        db.refresh(new_entry)

    return entries_created
