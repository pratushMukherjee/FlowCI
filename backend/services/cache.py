"""Redis caching layer for pipeline status and metrics."""

import json
import os

import redis


class CacheService:
    """Redis-backed cache for pipeline data."""

    def __init__(self):
        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        try:
            self.client = redis.from_url(redis_url, decode_responses=True)
            self.client.ping()
            self.connected = True
        except (redis.ConnectionError, redis.exceptions.ConnectionError):
            self.client = None
            self.connected = False

    def get_pipeline_status(self, pipeline_id: str) -> str | None:
        if not self.connected:
            return None
        return self.client.get(f"pipeline:{pipeline_id}:status")

    def set_pipeline_status(self, pipeline_id: str, status: str, ttl: int = 300):
        if not self.connected:
            return
        self.client.setex(f"pipeline:{pipeline_id}:status", ttl, status)

    def get_run_count(self, pipeline_id: str) -> int:
        if not self.connected:
            return 0
        val = self.client.get(f"pipeline:{pipeline_id}:run_count")
        return int(val) if val else 0

    def increment_run_count(self, pipeline_id: str):
        if not self.connected:
            return
        self.client.incr(f"pipeline:{pipeline_id}:run_count")

    def get_metrics(self) -> dict:
        """Get aggregated pipeline metrics from cache."""
        if not self.connected:
            return {"total_runs": 0, "cache_hits": 0}

        return {
            "total_runs": int(self.client.get("metrics:total_runs") or 0),
            "cache_hits": int(self.client.get("metrics:cache_hits") or 0),
        }

    def record_metric(self, key: str):
        if not self.connected:
            return
        self.client.incr(f"metrics:{key}")

    def invalidate_pipeline(self, pipeline_id: str):
        if not self.connected:
            return
        keys = self.client.keys(f"pipeline:{pipeline_id}:*")
        if keys:
            self.client.delete(*keys)

    def is_connected(self) -> bool:
        if not self.connected:
            return False
        try:
            self.client.ping()
            return True
        except Exception:
            return False


# Singleton instance
cache = CacheService()
