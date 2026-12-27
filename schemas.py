from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class EntryCreate(BaseModel):
    category: str
    value: float = Field(gt=0)
    unit: Literal["reps", "minutes", "hours"]


class EntryRead(EntryCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime

class EntryReadBulk(BaseModel):
    entry: EntryRead

class AiCreateEntry(BaseModel):
    category: str
    value: float
    unit: Literal["reps", "minutes", "hours"]

class AiCreateEntryBulk(BaseModel):
    entries: list[AiCreateEntry]

class Parse(BaseModel):
    text: str = Field(min_length=1, max_length=300)


class DayMinutes(BaseModel):
    date: date
    minutes: float


class CategoryTotal(BaseModel):
    category: str
    value: float


class WeekStats(BaseModel):
    days: list[DayMinutes]
    minutes: list[CategoryTotal]
    reps: list[CategoryTotal]
