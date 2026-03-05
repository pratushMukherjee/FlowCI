"""Pipeline CRUD API tests."""


class TestPipelines:
    def test_create_pipeline(self, client):
        resp = client.post("/api/v1/pipelines", json={
            "name": "test-pipeline",
            "language": "python",
            "steps": [{"name": "Install", "command": "pip install", "order": 0}],
        })
        assert resp.status_code == 201
        data = resp.json()
        assert data["name"] == "test-pipeline"
        assert data["language"] == "python"
        assert len(data["steps"]) == 1

    def test_list_pipelines(self, client):
        client.post("/api/v1/pipelines", json={"name": "p1", "language": "python"})
        client.post("/api/v1/pipelines", json={"name": "p2", "language": "node"})
        resp = client.get("/api/v1/pipelines")
        assert resp.status_code == 200
        assert resp.json()["total"] == 2

    def test_get_pipeline(self, client):
        r = client.post("/api/v1/pipelines", json={"name": "get-test", "language": "go"})
        pid = r.json()["id"]
        resp = client.get(f"/api/v1/pipelines/{pid}")
        assert resp.status_code == 200
        assert resp.json()["name"] == "get-test"

    def test_get_pipeline_not_found(self, client):
        resp = client.get("/api/v1/pipelines/nonexistent")
        assert resp.status_code == 404

    def test_delete_pipeline(self, client):
        r = client.post("/api/v1/pipelines", json={"name": "del-test"})
        pid = r.json()["id"]
        resp = client.delete(f"/api/v1/pipelines/{pid}")
        assert resp.status_code == 204
        assert client.get(f"/api/v1/pipelines/{pid}").status_code == 404

    def test_duplicate_name_rejected(self, client):
        client.post("/api/v1/pipelines", json={"name": "dup"})
        resp = client.post("/api/v1/pipelines", json={"name": "dup"})
        assert resp.status_code == 409

    def test_update_pipeline(self, client):
        r = client.post("/api/v1/pipelines", json={"name": "update-test"})
        pid = r.json()["id"]
        resp = client.patch(f"/api/v1/pipelines/{pid}", json={"branch": "develop"})
        assert resp.status_code == 200
        assert resp.json()["branch"] == "develop"

    def test_health_check(self, client):
        resp = client.get("/health")
        assert resp.status_code == 200
        assert resp.json()["status"] == "healthy"
