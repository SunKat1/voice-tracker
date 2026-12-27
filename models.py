from datetime import datetime

from sqlalchemy import DateTime, func, CheckConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class EntryDB(Base):
    __tablename__ = "entries"
    __table_args__ = (
        CheckConstraint("value > 0", name="entries_value_check"),
        CheckConstraint("unit IN ('minutes', 'reps', 'km', 'pages', 'liters', 'steps')", name="entries_unit_check"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    category: Mapped[str]
    value: Mapped[float]
    unit: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )