from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_robots():
    response = client.get("/robots")
    assert response.status_code == 200
    robots = response.json()
    assert len(robots) == 3
    assert robots[0]["name"] == "Орион"


def test_get_robot_by_id():
    response = client.get("/robots/1")
    assert response.status_code == 200
    robot = response.json()
    assert robot["id"] == 1
    assert robot["name"] == "Орион"
    assert robot["battery"] == 80


def test_get_missing_robot():
    response = client.get("/robots/100")
    assert response.status_code == 404
    assert response.json()["detail"] == "Робот не найден"


def test_get_robots_needing_charging():
    response = client.get("/robots?needs_charging=true")
    assert response.status_code == 200
    robots = response.json()
    assert len(robots) == 1
    assert robots[0]["name"] == "Вега"
    assert robots[0]["battery"] <= 20
