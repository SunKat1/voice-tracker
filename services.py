from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo


# Единица из фразы -> на что умножить и в какой единице хранить
CONVERSIONS = {
    "hours": (60, "minutes"),
    "meters": (0.001, "km"),
    "ml": (0.001, "liters"),
}


def to_stored_unit(value: float, unit: str) -> tuple[float, str]:
    if unit not in CONVERSIONS:
        return value, unit
    factor, stored_unit = CONVERSIONS[unit]
    return round(value * factor, 6), stored_unit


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


def week_stats(entries, last_day: date, tz: str) -> dict:
    """Минуты по дням и категориям и остальные единицы за 7 дней, включая last_day."""
    zone = ZoneInfo(tz)
    days = {last_day - timedelta(days=ago): 0 for ago in range(6, -1, -1)}
    minutes = {}
    other = {}
    for entry in entries:
        if entry.unit == "minutes":
            days[entry.created_at.astimezone(zone).date()] += entry.value
            minutes[entry.category] = minutes.get(entry.category, 0) + entry.value
        else:
            key = (entry.unit, entry.category)
            other[key] = other.get(key, 0) + entry.value
    return {
        "days": [{"date": day, "minutes": round(value, 2)} for day, value in days.items()],
        "minutes": [
            {"category": category, "value": round(value, 2)}
            for category, value in sorted(minutes.items(), key=lambda item: -item[1])
        ],
        "other": [
            {"category": category, "value": round(value, 2), "unit": unit}
            for (unit, category), value in sorted(other.items())
        ],
    }
