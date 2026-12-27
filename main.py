from datetime import date, datetime, timedelta
from itertools import chain
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from config import settings
from sqlalchemy.orm import Session
from models import EntryDB
from schemas import EntryRead, EntryCreate, Parse, WeekStats
from database import get_db
from services import day_bounds, sum_entries, to_stored_unit, week_stats
from ai import parse_phrase, stream_summary
from google.genai import errors
from httpx2 import HTTPError
from pydantic import ValidationError
import crud

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


def day_bounds_or_422(day: date, tz: str) -> tuple[datetime, datetime]:
    try:
        return day_bounds(day, tz)
    except (ZoneInfoNotFoundError, ValueError, OverflowError, OSError):
        raise HTTPException(status_code=422, detail="Unknown time zone or date out of range")


def today_or_422(tz: str) -> date:
    try:
        return datetime.now(ZoneInfo(tz)).date()
    except (ZoneInfoNotFoundError, ValueError, OSError):
        raise HTTPException(status_code=422, detail="Unknown time zone")


def model_error(e: Exception) -> HTTPException:
    print(e)
    if isinstance(e, errors.APIError) and e.code in (429, 503):
        return HTTPException(status_code=503, detail="Model is overloaded, try again later")
    return HTTPException(status_code=502, detail="Model is not available right now, try again later")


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
    start, end = day_bounds_or_422(day, tz)
    return crud.get_entries(db, category, start, end)



@app.post("/entries", response_model=EntryRead, status_code=201)
def create_entry(data: EntryCreate, db: Session = Depends(get_db)):
    value, unit = to_stored_unit(data.value, data.unit)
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
    except (errors.APIError, HTTPError) as e:
        raise model_error(e)
    except ValidationError as e:
        print(e)
        raise HTTPException(status_code=502, detail="Model returned unprocessable answer")
    entries_created = []
    for entry in model_response:
        value, unit = to_stored_unit(entry.value, entry.unit)
        parsed_entry = EntryDB(category=entry.category, value=value, unit=unit)
        entries_created.append(parsed_entry)
        db.add(parsed_entry)

    db.commit()
    for new_entry in entries_created:
        db.refresh(new_entry)

    return entries_created


@app.get("/summary")
def get_summary(
    day: date = Query(alias="date"),
    tz: str = "UTC",
    db: Session = Depends(get_db),
):
    start, end = day_bounds_or_422(day, tz)
    entries = crud.get_entries(db, start=start, end=end)
    if not entries:
        raise HTTPException(status_code=404, detail="No entries for this day")

    stream = stream_summary(sum_entries(entries))
    # Первый кусок ждём до начала ответа: потом статус 200 уже не поменять на 502/503
    try:
        first = next(stream, None)
    except (errors.APIError, HTTPError) as e:
        raise model_error(e)
    if first is None:
        raise HTTPException(status_code=502, detail="Model returned empty answer")
    return StreamingResponse(chain([first], stream), media_type="text/plain")


@app.get("/week", response_model=WeekStats)
def get_week(tz: str = "UTC", db: Session = Depends(get_db)):
    today = today_or_422(tz)
    start, _ = day_bounds(today - timedelta(days=6), tz)
    _, end = day_bounds(today, tz)
    return week_stats(crud.get_entries(db, start=start, end=end), today, tz)
