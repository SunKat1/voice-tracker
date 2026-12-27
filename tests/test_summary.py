from fastapi.testclient import TestClient
from google.genai import errors
import pytest

import main
from models import EntryDB
from services import sum_entries

client = TestClient(main.app)
URL = "/summary?date=2026-12-22&tz=Europe/Berlin"

ENTRIES = [
    EntryDB(category="reading", value=45, unit="minutes"),
    EntryDB(category="pushups", value=20, unit="reps"),
    EntryDB(category="reading", value=30.5, unit="minutes"),
]


@pytest.fixture(autouse=True)
def day_with_entries(monkeypatch):
    monkeypatch.setattr(main.crud, "get_entries", lambda *args, **kwargs: ENTRIES)


def fail_with(code):
    def stream(totals):
        raise errors.APIError(code, {"error": {"message": "fail", "status": "FAIL"}})
        yield
    return stream


def test_sum_entries_adds_values_of_same_category():
    assert sum_entries(ENTRIES) == ["reading: 75.5 minutes", "pushups: 20 reps"]


def test_summary_returns_all_chunks(monkeypatch):
    monkeypatch.setattr(main, "stream_summary", lambda totals: iter(["Ты читал ", "и отжимался."]))
    response = client.get(URL)
    assert response.status_code == 200
    assert response.text == "Ты читал и отжимался."


@pytest.mark.parametrize("model_code, status", [(503, 503), (429, 503), (500, 502), (400, 502)])
def test_model_errors_have_clear_status(monkeypatch, model_code, status):
    monkeypatch.setattr(main, "stream_summary", fail_with(model_code))
    assert client.get(URL).status_code == status


def test_empty_model_answer_returns_502(monkeypatch):
    monkeypatch.setattr(main, "stream_summary", lambda totals: iter([]))
    assert client.get(URL).status_code == 502


def test_day_without_entries_does_not_call_model(monkeypatch):
    monkeypatch.setattr(main.crud, "get_entries", lambda *args, **kwargs: [])
    monkeypatch.setattr(main, "stream_summary", lambda totals: pytest.fail("model was called"))
    assert client.get(URL).status_code == 404
