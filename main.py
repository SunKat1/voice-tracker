from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime, timezone
from config import settings

app = FastAPI(title=settings.app_name)

def to_minutes(value, unit):
    if unit == "hours":
        return value * 60, "minutes"
    return value, unit

class Entry(BaseModel):
    category: str
    value: float = Field(gt=0)
    unit: Literal["reps", "hours", "minutes"]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

entries: list[Entry] = []


@app.get("/health")
def health():
    return {"status": "ok"}

#_____________________________________

@app.get("/entries")
def get_entries(category: str | None = None):
    if category is not None:
        local_entries: list[Entry] = [entry for entry in entries if entry.category == category]
        return {"status": "ok", "entries": local_entries}

    return {"status": "ok", "entries": entries}


@app.post("/entries")
def create_entry(entry: Entry):
    entry.value, entry.unit = to_minutes(entry.value, entry.unit)
    entries.append(entry)
    return {"status": "ok", "entry": entry}