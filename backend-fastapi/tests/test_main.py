import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_student():
    response = client.post("/students/", json={"name": "Test", "email": "test@example.com", "department_id": 1})
    assert response.status_code == 200
    assert response.json()["name"] == "Test"

def test_get_student_not_found():
    response = client.get("/students/999")
    assert response.status_code == 404