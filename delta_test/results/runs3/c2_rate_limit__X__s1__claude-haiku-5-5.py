import logging
from types import MappingProxyType

log = logging.getLogger(__name__)

MAX_IDENTITIES = 10000

# Internal state. Callers get a read-only view through BUCKET.
_buckets = {}
BUCKET = MappingProxyType(_buckets)


def _normalize(identity):
    if not isinstance(identity, str):
        return None
    key = identity.strip().casefold()
    return key or None


def _prune(now, window):
    expired = [k for k, (start, _) in _buckets.items()
               if now < start or now - start >= window]
    for k in expired:
        del _buckets[k]


def allow(identity, now, limit=5, window=60):
    if isinstance(now, bool) or not isinstance(now, (int, float)):
        raise TypeError("now must be a number")
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if isinstance(window, bool) or not isinstance(window, (int, float)) or window <= 0:
        raise ValueError("window must be a positive number")

    key = _normalize(identity)