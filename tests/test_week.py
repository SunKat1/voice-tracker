from datetime import date, datetime, timezone

from fastapi.testclient import TestClient
import pytest

import main
from models import EntryDB
from services import week_stats

client = TestClient(main.app)
LAST_DAY = date(2026, 12, 27)


def entry(category, value, unit, day, hour=12, minute=0):
    created_at = datetime(2026, 12, day, hour, minute, tzinfo=timezone.utc)
    return EntryDB(category=category, value=value, unit=unit, created_at=created_at)


def test_empty_week_has_seven_zero_days_in_order():
    stats = week_stats([], LAST_DAY, "UTC")
    assert [day["date"].day for day in stats["days"]] == [21, 22, 23, 24, 25, 26, 27]
    assert all(day["minutes"] == 0 for day in stats["days"])
    assert stats["minutes"] == stats["other"] == []


def test_minutes_and_other_units_are_not_mixed():
    entries = [
        entry("reading", 30, "minutes", 27),
        entry("running", 50, "minutes", 27),
        entry("reading", 45, "minutes", 26),
        entry("pushups", 60, "reps", 27),
        entry("running", 10, "km", 27),
        entry("running", 5.5, "km", 25),
    ]
    stats = week_stats(entries, LAST_DAY, "UTC")
    assert [day["minutes"] for day in stats["days"]] == [0, 0, 0, 0, 0, 45, 80]
    assert stats["minutes"] == [
        {"category": "reading", "value": 75},
        {"category": "running", "value": 50},
    ]
    assert stats["other"] == [
        {"category": "running", "value": 15.5, "unit": "km"},
        {"category": "pushups", "value": 60, "unit": "reps"},
    ]


def test_entry_after_local_midnight_goes_to_next_day():
    late = [entry("reading", 10, "minutes", 26, 23, 30)]
    assert week_stats(late, LAST_DAY, "Europe/Berlin")["days"][-1]["minutes"] == 10
    assert week_stats(late, LAST_DAY, "UTC")["days"][-2]["minutes"] == 10


def test_week_endpoint_asks_for_seven_days(monkeypatch):
    period = {}
    monkeypatch.setattr(main.crud, "get_entries", lambda db, **kwargs: period.update(kwargs) or [])
    response = client.get("/week?tz=UTC")
    assert response.status_code == 200
    assert len(response.json()["days"]) == 7
    assert (period["end"] - period["start"]).days == 7


@pytest.mark.parametrize("tz", ["Mars/Base", "Europe", ""])
def test_week_with_bad_time_zone_returns_422(tz):
    assert client.get("/week", params={"tz": tz}).status_code == 422
