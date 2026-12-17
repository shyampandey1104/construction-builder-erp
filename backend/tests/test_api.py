from fastapi.testclient import TestClient
from app.main import app


def test_health_and_dashboard():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"

        dash = client.get("/api/dashboard")
        assert dash.status_code == 200
        assert "projects" in dash.json()["counts"]


def test_crud_projects():
    with TestClient(app) as client:
        payload = {'project_code': 'SITE-MUM-01', 'project_name': 'Skyline Greens Tower B', 'location': 'Thane West, Mumbai', 'budget_lakhs': 2400, 'status': 'In Progress'}
        created = client.post("/api/projects", json=payload)
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/api/projects")
        assert listed.status_code == 200
        assert any(r["id"] == item_id for r in listed.json())

        deleted = client.delete(f"/api/projects/{item_id}")
        assert deleted.status_code == 204
