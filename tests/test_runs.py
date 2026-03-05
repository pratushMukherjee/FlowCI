"""Build run API tests."""

import time


class TestRuns:
    def _create_pipeline(self, client):
        r = client.post("/api/v1/pipelines", json={
            "name": f"run-test-{time.time()}",
            "language": "python",
            "steps": [
                {"name": "Install", "command": "pip install", "order": 0},
                {"name": "Test", "command": "pytest", "order": 1},
            ],
        })
        return r.json()["id"]

    def test_trigger_run(self, client):
        pid = self._create_pipeline(client)
        resp = client.post(f"/api/v1/pipelines/{pid}/runs")
        assert resp.status_code == 201
        data = resp.json()
        assert data["run_number"] == 1
        assert data["status"] == "queued"
        assert len(data["step_results"]) == 2

    def test_list_runs(self, client):
        pid = self._create_pipeline(client)
        client.post(f"/api/v1/pipelines/{pid}/runs")
        client.post(f"/api/v1/pipelines/{pid}/runs")
        resp = client.get(f"/api/v1/pipelines/{pid}/runs")
        assert resp.status_code == 200
        assert resp.json()["total"] == 2

    def test_get_run(self, client):
        pid = self._create_pipeline(client)
        r = client.post(f"/api/v1/pipelines/{pid}/runs")
        run_id = r.json()["id"]
        resp = client.get(f"/api/v1/runs/{run_id}")
        assert resp.status_code == 200
        assert resp.json()["id"] == run_id

    def test_cancel_run(self, client):
        pid = self._create_pipeline(client)
        r = client.post(f"/api/v1/pipelines/{pid}/runs")
        run_id = r.json()["id"]
        resp = client.post(f"/api/v1/runs/{run_id}/cancel")
        assert resp.status_code == 200
        assert resp.json()["status"] == "cancelled"

    def test_run_number_increments(self, client):
        pid = self._create_pipeline(client)
        r1 = client.post(f"/api/v1/pipelines/{pid}/runs").json()
        r2 = client.post(f"/api/v1/pipelines/{pid}/runs").json()
        assert r1["run_number"] == 1
        assert r2["run_number"] == 2

    def test_trigger_nonexistent_pipeline(self, client):
        resp = client.post("/api/v1/pipelines/fake-id/runs")
        assert resp.status_code == 404
