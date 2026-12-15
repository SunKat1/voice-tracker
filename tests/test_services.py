from services import to_minutes
import pytest

def test_hours_are_converted_to_minutes():
    value, unit = to_minutes(1.5, "hours")
    assert value == 90
    assert unit == "minutes"


def test_less_than_zero_hours_are_converted_to_minutes():
    value, unit = to_minutes(0.01, "hours")
    assert value == pytest.approx(0.6)
    assert unit == "minutes"


def test_minutes_stays_as_is():
    value, unit = to_minutes(30, "minutes")
    assert value == 30
    assert unit == "minutes"


def test_reps_stays_as_is():
    value, unit = to_minutes(30, "reps")
    assert value == 30
    assert unit == "reps"

def test_unknown_unit_stays_as_is():
    value, unit = to_minutes(30, "km")
    assert value == 30
    assert unit == "km"