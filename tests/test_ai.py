"""AI analysis service tests."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.ai_analyzer import analyze_failure, optimize_pipeline


class TestAIAnalyzer:
    def test_detect_module_not_found(self):
        result = analyze_failure("ModuleNotFoundError: No module named 'requests'", "")
        assert result.category == "dependency"
        assert "requirements.txt" in result.suggested_fix.lower()
        assert result.confidence > 0.5

    def test_detect_syntax_error(self):
        result = analyze_failure("SyntaxError: invalid syntax", "File 'main.py', line 42")
        assert result.category == "code"
        assert "linter" in result.suggested_fix.lower()

    def test_detect_test_failure(self):
        result = analyze_failure("", "FAILED tests/test_api.py::test_create - AssertionError")
        assert result.category == "test"

    def test_detect_npm_error(self):
        result = analyze_failure("npm ERR! Could not resolve dependency", "")
        assert result.category == "dependency"

    def test_detect_timeout(self):
        result = analyze_failure("timeout exceeded after 300s", "")
        assert result.category == "performance"

    def test_detect_disk_space(self):
        result = analyze_failure("ENOSPC: no space left on device", "")
        assert result.category == "infrastructure"

    def test_detect_oom(self):
        result = analyze_failure("OOMKilled", "Container exceeded memory limit")
        assert result.category == "infrastructure"

    def test_unknown_error_fallback(self):
        result = analyze_failure("some random unknown error xyz123", "")
        assert result.category == "unknown"
        assert result.confidence < 0.5

    def test_optimize_pipeline(self):
        result = optimize_pipeline("test-id", ["Install", "Lint", "Test", "Build"])
        assert len(result.recommendations) >= 5
        assert "30" in result.estimated_speedup

    def test_optimize_with_many_steps(self):
        steps = [f"Step{i}" for i in range(8)]
        result = optimize_pipeline("test-id", steps)
        assert any("splitting" in r.lower() for r in result.recommendations)


class TestAIEndpoints:
    def test_analyze_endpoint(self, client):
        # Create pipeline and run first
        p = client.post("/api/v1/pipelines", json={"name": "ai-test"}).json()
        r = client.post(f"/api/v1/pipelines/{p['id']}/runs").json()

        resp = client.post("/api/v1/ai/analyze", json={
            "run_id": r["id"],
            "error_message": "ModuleNotFoundError: flask",
        })
        assert resp.status_code == 200
        assert resp.json()["category"] == "dependency"

    def test_optimize_endpoint(self, client):
        p = client.post("/api/v1/pipelines", json={"name": "opt-test"}).json()
        resp = client.post("/api/v1/ai/optimize", json={
            "pipeline_id": p["id"],
            "steps": ["Install", "Test"],
        })
        assert resp.status_code == 200
        assert len(resp.json()["recommendations"]) > 0
