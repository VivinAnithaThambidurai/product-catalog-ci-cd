import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app


def test_home_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"CI/CD Automation Project Running" in response.data


def test_health_route():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.is_json
    assert response.get_json()["status"] == "ok"


def test_version_route():
    client = app.test_client()
    response = client.get("/version")
    assert response.status_code == 200
    assert response.get_json()["version"] == "1.0.0"


def test_status_route():
    client = app.test_client()
    response = client.get("/status")
    data = response.get_json()
    assert response.status_code == 200
    assert data["service"] == "python-ci-cd-automation"
    assert data["healthy"] is True


def test_ping_route():
    client = app.test_client()
    response = client.get("/ping")
    assert response.status_code == 200
    assert response.get_json()["message"] == "pong"


def test_invalid_route():
    client = app.test_client()
    response = client.get("/invalid")
    assert response.status_code == 404


def test_multiple_requests():
    client = app.test_client()
    for _ in range(5):
        response = client.get("/health")
        assert response.status_code == 200


def test_json_response():
    client = app.test_client()
    response = client.get("/status")
    assert response.is_json


def test_service_name():
    client = app.test_client()
    response = client.get("/status")
    assert response.get_json()["service"] == "python-ci-cd-automation"


def test_health_value():
    client = app.test_client()
    response = client.get("/status")
    assert response.get_json()["healthy"] is True