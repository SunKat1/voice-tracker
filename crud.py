from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import EntryDB


def get_categories(db: Session) -> list[str]:
    stmt = select(EntryDB.category).distinct().order_by(EntryDB.category)
    return list(db.scalars(stmt))


def get_entries(
    db: Session,
    category: str | None = None,
    start: datetime | None = None,
    end: datetime | None = None,
) -> list[EntryDB]:
    stmt = select(EntryDB).order_by(EntryDB.created_at.desc())
    if category is not None:
        stmt = stmt.where(EntryDB.category == category)
    if start is not None:
        stmt = stmt.where(EntryDB.created_at >= start)
    if end is not None:
        stmt = stmt.where(EntryDB.created_at < end)
    return list(db.scalars(stmt))
