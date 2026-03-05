"""Redis cache service tests (graceful when Redis is unavailable)."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.cache import CacheService


class TestCacheService:
    def test_cache_init_graceful(self):
        """Cache should initialize without error even if Redis is down."""
        cache = CacheService()
        # Should not raise — just sets connected=False
        assert isinstance(cache.connected, bool)

    def test_get_pipeline_status_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            assert cache.get_pipeline_status("test") is None

    def test_set_pipeline_status_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            cache.set_pipeline_status("test", "running")  # Should not raise

    def test_get_metrics_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            metrics = cache.get_metrics()
            assert metrics["total_runs"] == 0

    def test_is_connected(self):
        cache = CacheService()
        result = cache.is_connected()
        assert isinstance(result, bool)

    def test_invalidate_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            cache.invalidate_pipeline("test")  # Should not raise

    def test_increment_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            cache.increment_run_count("test")  # Should not raise

    def test_run_count_no_redis(self):
        cache = CacheService()
        if not cache.connected:
            assert cache.get_run_count("test") == 0
