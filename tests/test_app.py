import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert "Chess Club" in data
    assert "Soccer Team" in data


def test_signup_for_activity():
    response = client.post("/activities/Chess Club/signup?email=newstudent@mergington.edu")
    assert response.status_code == 200
    assert "Signed up" in response.json()["message"]


def test_signup_duplicate_rejected():
    response = client.post("/activities/Chess Club/signup?email=michael@mergington.edu")
    assert response.status_code == 400


def test_signup_unknown_activity():
    response = client.post("/activities/Unknown/signup?email=test@mergington.edu")
    assert response.status_code == 404


def test_unregister_from_activity():
    client.post("/activities/Art Club/signup?email=artist@mergington.edu")
    response = client.delete("/activities/Art Club/unregister?email=artist@mergington.edu")
    assert response.status_code == 200
    assert "Unregistered" in response.json()["message"]
