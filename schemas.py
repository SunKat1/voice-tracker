from datetime import datetime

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

class EntryCreateBulk(BaseModel):
    entries: list[EntryCreate]