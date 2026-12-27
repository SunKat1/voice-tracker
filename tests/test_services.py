from datetime import date, datetime, timedelta, timezone

from services import day_bounds, to_stored_unit
import pytest

def test_hours_are_converted_to_minutes():
    value, unit = to_stored_unit(1.5, "hours")
    assert value == 90
    assert unit == "minutes"


def test_less_than_zero_hours_are_converted_to_minutes():
    value, unit = to_stored_unit(0.01, "hours")
    assert value == pytest.approx(0.6)
    assert unit == "minutes"


def test_minutes_stays_as_is():
    value, unit = to_stored_unit(30, "minutes")
    assert value == 30
    assert unit == "minutes"


def test_reps_stays_as_is():
    value, unit = to_stored_unit(30, "reps")
    assert value == 30
    assert unit == "reps"

@pytest.mark.parametrize(
    "value, unit, expected",
    [
        (500, "meters", (0.5, "km")),
        (700, "ml", (0.7, "liters")),
        (30, "pages", (30, "pages")),
        (10000, "steps", (10000, "steps")),
    ],
)
def test_distance_volume_pages_and_steps(value, unit, expected):
    assert to_stored_unit(value, unit) == expected


def test_km_stays_as_is():
    value, unit = to_stored_unit(30, "km")
    assert value == 30
    assert unit == "km"


def test_day_starts_at_local_midnight():
    start, end = day_bounds(date(2026, 12, 22), "Europe/Berlin")
    assert start == datetime(2026, 12, 21, 23, 0, tzinfo=timezone.utc)
    assert end == datetime(2026, 12, 22, 23, 0, tzinfo=timezone.utc)


def test_same_moment_belongs_to_different_days_in_different_zones():
    moment = datetime(2026, 12, 21, 23, 30, tzinfo=timezone.utc)

    berlin_start, berlin_end = day_bounds(date(2026, 12, 22), "Europe/Berlin")
    utc_start, utc_end = day_bounds(date(2026, 12, 22), "UTC")

    assert berlin_start <= moment < berlin_end
    assert not utc_start <= moment < utc_end


def test_day_has_23_hours_when_clocks_go_forward():
    start, end = day_bounds(date(2026, 3, 29), "Europe/Berlin")
    assert end.astimezone(timezone.utc) - start.astimezone(timezone.utc) == timedelta(hours=23)
