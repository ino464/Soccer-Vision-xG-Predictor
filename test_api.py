from fastapi.testclient import TestClient

from api import app

client = TestClient(app)


def test_shot_with_keeper():
    response = client.post("/predict", json={"x": 108, "y": 40, "keeper": True})
    assert response.status_code == 200
    assert response.json() == {"xg": 0.196}


def test_open_goal():
    response = client.post("/predict", json={"x": 108, "y": 40, "keeper": False})
    assert response.status_code == 200
    assert response.json() == {"xg": 0.392}


def test_shot_outside_pitch():
    response = client.post("/predict", json={"x": 500, "y": 40})
    assert response.status_code == 422