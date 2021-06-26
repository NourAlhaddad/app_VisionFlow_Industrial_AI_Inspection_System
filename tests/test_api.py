from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_devices():
    response = client.get("/api/devices")
    assert response.status_code == 200
    assert response.json()[0]["camera_id"]


def test_create_and_retrieve_inspection():
    created = client.post("/api/inspection", json={"camera_id": "test-camera"})
    assert created.status_code == 200
    record = created.json()
    fetched = client.get(f"/api/inspection/{record['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["external_id"] == record["external_id"]


def test_upload_rejects_invalid_image():
    response = client.post(
        "/api/image/upload",
        files={"file": ("bad.jpg", b"not-an-image", "image/jpeg")},
    )
    assert response.status_code == 400


def test_metrics():
    response = client.get("/api/metrics")
    assert response.status_code == 200
    assert {"total", "pass", "fail", "review_required"} <= response.json().keys()
