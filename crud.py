from sqlalchemy import select
from sqlalchemy.orm import Session

from models import EntryDB


def get_categories(db: Session) -> list[str]:
    stmt = select(EntryDB.category).distinct().order_by(EntryDB.category)
    return list(db.scalars(stmt))