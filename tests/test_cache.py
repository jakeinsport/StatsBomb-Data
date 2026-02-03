import pytest       # noqa: F401
from sbanalyst.infra.cache import SimpleCache, cache_result


def test_simple_cache_set_get():
    cache = SimpleCache()
    cache.set("key", "value")
    assert cache.get("key") == "value"
    assert cache.get("missing") is None


def test_cache_result_decorator():
    calls = {"count": 0}

    @cache_result
    def add(a, b):
        calls["count"] += 1
        return a + b

    # First call executes function
    assert add(1, 2) == 3
    assert calls["count"] == 1

    # Second call uses cache
    assert add(1, 2) == 3
    assert calls["count"] == 1

    # Different args triggers new call
    assert add(2, 3) == 5
    assert calls["count"] == 2
