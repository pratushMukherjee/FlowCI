"""AI-powered build failure analysis and pipeline optimization."""

import os
from ..schemas import AIAnalyzeResponse, AIOptimizeResponse


# Error pattern database for rule-based fallback
ERROR_PATTERNS = {
    "ModuleNotFoundError": {
        "category": "dependency",
        "root_cause": "Missing Python dependency — the module is not installed in the build environment.",
        "fix": "Add the missing module to requirements.txt and ensure `pip install -r requirements.txt` runs before tests.",
    },
    "ImportError": {
        "category": "dependency",
        "root_cause": "Import failed — either the package is missing or there's a version incompatibility.",
        "fix": "Pin dependency versions in requirements.txt. Run `pip check` to detect conflicts.",
    },
    "SyntaxError": {
        "category": "code",
        "root_cause": "Python syntax error in source code — likely introduced in a recent commit.",
        "fix": "Check the file and line number in the traceback. Run a linter (ruff/flake8) before committing.",
    },
    "FAILED": {
        "category": "test",
        "root_cause": "One or more test cases failed. This could be a regression or a flaky test.",
        "fix": "Review the test output. If the failure is intermittent, mark the test as flaky and investigate race conditions.",
    },
    "npm ERR": {
        "category": "dependency",
        "root_cause": "npm dependency resolution failed — likely a version conflict or missing package.",
        "fix": "Delete node_modules and package-lock.json, then run `npm install` again. Check for peer dependency conflicts.",
    },
    "ENOSPC": {
        "category": "infrastructure",
        "root_cause": "Disk space exhausted in the build environment.",
        "fix": "Clean up Docker images/layers. Add `docker system prune` to CI cleanup steps.",
    },
    "timeout": {
        "category": "performance",
        "root_cause": "Build step exceeded the timeout limit.",
        "fix": "Increase the timeout, optimize the slow step, or split it into parallel tasks.",
    },
    "permission denied": {
        "category": "infrastructure",
        "root_cause": "File or command permission issue in the build environment.",
        "fix": "Check file permissions. If running in Docker, ensure the user has appropriate access.",
    },
    "exit code 1": {
        "category": "general",
        "root_cause": "A build command exited with a non-zero status code.",
        "fix": "Check the command output above the error for the actual failure reason.",
    },
    "OOMKilled": {
        "category": "infrastructure",
        "root_cause": "Container ran out of memory during the build.",
        "fix": "Increase memory limits. Optimize memory usage in tests (batch processing, lazy loading).",
    },
}


def analyze_failure(error_message: str, log: str) -> AIAnalyzeResponse:
    """Analyze a build failure and return diagnosis."""
    combined = f"{error_message} {log}".lower()

    for pattern, info in ERROR_PATTERNS.items():
        if pattern.lower() in combined:
            return AIAnalyzeResponse(
                root_cause=info["root_cause"],
                suggested_fix=info["fix"],
                confidence=0.85,
                category=info["category"],
            )

    # Try OpenAI if available
    api_key = os.getenv("OPENAI_API_KEY", "")
    if api_key:
        return _ai_analyze(error_message, log, api_key)

    return AIAnalyzeResponse(
        root_cause="Unable to determine root cause from the provided error and log.",
        suggested_fix="1. Check the full build log for the first error. 2. Verify all dependencies. 3. Try reproducing locally.",
        confidence=0.3,
        category="unknown",
    )


def _ai_analyze(error: str, log: str, api_key: str) -> AIAnalyzeResponse:
    """Use OpenAI to analyze the build failure."""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a CI/CD build failure analyst. Analyze the error and provide: root_cause, suggested_fix, confidence (0-1), category (dependency/code/test/infrastructure/performance)."},
                {"role": "user", "content": f"Error: {error}\n\nBuild log:\n{log[:2000]}"},
            ],
        )
        content = response.choices[0].message.content
        return AIAnalyzeResponse(
            root_cause=content,
            suggested_fix="See analysis above.",
            confidence=0.8,
            category="ai-analyzed",
        )
    except Exception:
        return AIAnalyzeResponse(
            root_cause=f"Error encountered: {error}",
            suggested_fix="Check build logs and try reproducing locally.",
            confidence=0.4,
            category="unknown",
        )


def optimize_pipeline(pipeline_id: str, steps: list[str]) -> AIOptimizeResponse:
    """Suggest optimizations for a pipeline."""
    recommendations = [
        "Enable dependency caching to skip reinstallation on unchanged lock files",
        "Run lint and unit tests in parallel to reduce total pipeline duration",
        "Use multi-stage Docker builds to minimize image size and build time",
        "Add a `changed files` filter to skip tests for non-code changes (docs, configs)",
        "Pin CI runner versions to prevent unexpected breaking changes",
    ]

    if len(steps) > 5:
        recommendations.append("Consider splitting into separate pipelines for faster feedback")
    if any("test" in s.lower() for s in steps):
        recommendations.append("Enable test result caching and only re-run tests affected by changed files")

    return AIOptimizeResponse(
        recommendations=recommendations,
        estimated_speedup="30-50% reduction in average pipeline duration",
    )
