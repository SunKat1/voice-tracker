from datetime import date
from zoneinfo import ZoneInfoNotFoundError

from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from sqlalchemy.orm import Session
from models import EntryDB
from schemas import EntryRead, EntryCreate, Parse
from database import get_db
from services import day_bounds, to_minutes
from ai import parse_phrase
from google.genai import errors
from pydantic import ValidationError
import crud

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
def get_entries(
    db: Session = Depends(get_db),
    category: str | None = None,
    day: date | None = Query(None, alias="date"),
    tz: str = "UTC",
):
    if day is None:
        return crud.get_entries(db, category)
    try:
        start, end = day_bounds(day, tz)
    except (ZoneInfoNotFoundError, ValueError, OverflowError, OSError):
        raise HTTPException(status_code=422, detail="Unknown time zone or date out of range")
    return crud.get_entries(db, category, start, end)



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
    categories = crud.get_categories(db)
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
