import logging

BUCKET = {}   # identity -> (window_start, count); tuples are immutable records, written only by allow()

MAX_BUCKETS = 10000

_logger = logging.getLogger(__name__)


def _normalize(identity):
    if not isinstance(identity, str):
        return None
    key = identity.strip().casefold()
    return key or None


def _evict_if_full(now, window):
    if len(BUCKET) < MAX_BUCKETS:
        return
    expired = [k for k, (start, _) in BUCKET.items() if now - start >= window]
    for k in expired:
        del BUCKET[k]
    while len(BUCKET) >= MAX_BUCKETS:
        oldest = next(iter(BUCKET))
        del BUCKET[oldest]


def allow(identity, now, limit=5, window=60):
    key = _normalize(identity)
    if key is None:
        _logger.warning("rate limit refused: empty or invalid identity")
        return False

    entry = BUCKET.get(key)

    if entry is None or now - entry[0] >= window:
        if entry is None:
            _evict_if_full(now, window)
        BUCKET[key] = (now, 1)
        return True

    window_start, count = entry
    if count < limit:
        BUCKET[key] = (window_start, count + 1)
        return True

    _logger.warning(
        "rate limit refused: identity=%r count=%d limit=%d window=%d",
        key, count, limit, window,
    )
    return False