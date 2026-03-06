import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app  # noqa: E402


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
    assert response.is_json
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
    assert response.is_json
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


def test_home_response_type():
    client = app.test_client()
    response = client.get("/")
    assert isinstance(response.data, bytes)


def test_health_contains_status_key():
    client = app.test_client()
    response = client.get("/health")
    data = response.get_json()
    assert "status" in data


def test_health_status_value():
    client = app.test_client()
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "ok"


def test_version_contains_version_key():
    client = app.test_client()
    response = client.get("/version")
    data = response.get_json()
    assert "version" in data


def test_version_response_type():
    client = app.test_client()
    response = client.get("/version")
    assert response.is_json


def test_ping_contains_message_key():
    client = app.test_client()
    response = client.get("/ping")
    data = response.get_json()
    assert "message" in data


def test_ping_message_value():
    client = app.test_client()
    response = client.get("/ping")
    data = response.get_json()
    assert data["message"] == "pong"


def test_status_contains_service_key():
    client = app.test_client()
    response = client.get("/status")
    data = response.get_json()
    assert "service" in data


def test_status_contains_healthy_key():
    client = app.test_client()
    response = client.get("/status")
    data = response.get_json()
    assert "healthy" in data


def test_not_found_response():
    client = app.test_client()
    response = client.get("/unknown-route")
    assert response.status_code == 404


def test_home_status_code():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_home_contains_project_text():
    client = app.test_client()
    response = client.get("/")
    assert b"CI/CD Automation Project Running" in response.data


def test_health_is_json():
    client = app.test_client()
    response = client.get("/health")
    assert response.is_json


def test_health_has_status_key():
    client = app.test_client()
    response = client.get("/health")
    data = response.get_json()
    assert "status" in data


def test_version_status_code():
    client = app.test_client()
    response = client.get("/version")
    assert response.status_code == 200


def test_version_is_json():
    client = app.test_client()
    response = client.get("/version")
    assert response.is_json


def test_ping_status_code():
    client = app.test_client()
    response = client.get("/ping")
    assert response.status_code == 200


def test_ping_is_json():
    client = app.test_client()
    response = client.get("/ping")
    assert response.is_json


def test_status_status_code():
    client = app.test_client()
    response = client.get("/status")
    assert response.status_code == 200


def test_status_is_json():
    client = app.test_client()
    response = client.get("/status")
    assert response.is_json
