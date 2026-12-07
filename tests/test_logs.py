
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "Log File Analysis API is running successfully"
    )


def test_get_all_logs():
    response = client.get("/logs")

    assert response.status_code == 200
    assert len(response.json()) == 6


def test_get_logs_by_level():
    response = client.get("/logs?level=ERROR")

    assert response.status_code == 200
    assert len(response.json()) == 2

    for log in response.json():
        assert log["level"] == "ERROR"


def test_get_logs_by_component():
    response = client.get("/logs?component=Payment")

    assert response.status_code == 200
    assert len(response.json()) == 2

    for log in response.json():
        assert log["component"] == "Payment"


def test_get_log_by_id():
    response = client.get("/logs/1")

    assert response.status_code == 200
    assert response.json()["log_id"] == 1


def test_log_not_found():
    response = client.get("/logs/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Log not found"


def test_log_statistics():
    response = client.get("/logs/stats")

    assert response.status_code == 200

    data = response.json()

    assert data["total_logs"] == 6
    assert data["logs_by_level"]["INFO"] == 3
    assert data["logs_by_level"]["WARNING"] == 1
    assert data["logs_by_level"]["ERROR"] == 2


def test_pagination():
    response = client.get("/logs?skip=0&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_invalid_time_range():
    response = client.get(
        "/logs",
        params={
            "start_time": "2025-05-07T10:02:00",
            "end_time": "2025-05-07T10:00:00"
        }
    )

    assert response.status_code == 400
