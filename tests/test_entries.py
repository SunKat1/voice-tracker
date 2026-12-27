from fastapi.testclient import TestClient
import pytest

from main import app

client = TestClient(app)


@pytest.mark.parametrize(
    "params",
    [
        {"date": "2026-12-22", "tz": "Mars/Base"},
        {"date": "2026-12-22", "tz": "Europe"},
        {"date": "2026-12-22", "tz": ""},
        {"date": "2026-02-31", "tz": "UTC"},
        {"date": "yesterday", "tz": "UTC"},
        {"date": "9999-12-31", "tz": "UTC"},
    ],
)
def test_bad_date_or_time_zone_returns_422(params):
    assert client.get("/entries", params=params).status_code == 422
