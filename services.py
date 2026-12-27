from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo


def to_minutes(value, unit):
    if unit == "hours":
        return value * 60, "minutes"
    return value, unit


def day_bounds(day: date, tz: str) -> tuple[datetime, datetime]:
    """Начало этого дня и начало следующего в часовом поясе tz."""
    zone = ZoneInfo(tz)
    start = datetime.combine(day, time.min, tzinfo=zone)
    end = datetime.combine(day + timedelta(days=1), time.min, tzinfo=zone)
    return start, end


def sum_entries(entries) -> list[str]:
    totals = {}
    for entry in entries:
        key = (entry.category, entry.unit)
        totals[key] = totals.get(key, 0) + entry.value
    return [f"{category}: {round(value, 2):g} {unit}" for (category, unit), value in totals.items()]
