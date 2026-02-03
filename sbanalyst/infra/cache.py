from functools import wraps
from sbanalyst.infra.logger import get_logger

log = get_logger("infra.cache")


class SimpleCache:
    def __init__(self):
        self.store = {}

    def get(self, key):
        return self.store.get(key)

    def set(self, key, value):
        self.store[key] = value


CACHE = SimpleCache()


def cache_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (func.__name__, args, tuple(sorted(kwargs.items())))

        cached = CACHE.get(key)
        if cached is not None:
            log.debug("cache hit: %s", func.__name__)
            return cached

        log.debug("cache miss: %s", func.__name__)
        result = func(*args, **kwargs)
        CACHE.set(key, result)
        return result

    return wrapper
