import logging
import math
import unicodedata

logger = logging.getLogger(__name__)

# identity -> (window_start, count). Tuples are immutable, so callers cannot
# edit a bucket in place; only allow() updates entries.
BUCKET = {}

# Upper bound on tracked identities to prevent unbounded memory growth.
MAX_BUCKETS = 10000


def _normalize(identity):
    """Return a canonical identity key, or None if the identity is unusable."""
    if not isinstance(identity, str):
        return None
    key = unicodedata.normalize("NFKC", identity).strip().casefold()
    return key or None


def _prune(now, window):
    """Drop buckets whose windows have fully expired."""
    expired = [k for k, (start, _) in BUCKET.items() if now - start >= window]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, (int, float)) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive number")
    if not isinstance(now, (int, float)) or isinstance(now, bool) or not math.isfinite(now):
        raise ValueError("now must be a finite number")

    key = _normalize(identity)
    if key is None:
        logger.warning("rate limit refused: missing or invalid identity (%r)", identity)
        return False

    entry = BUCKET.get(key)
    if entry is None or now - entry[0] >= window:
        # Start a new window (reset on expiry).
        start, count = now, 0
        if entry is None and len(BUCKET) >= MAX_BUCKETS:
            _prune(now, window)
            if len(BUCKET) >= MAX_BUCKETS:
                # Fail closed rather than evicting active buckets (which would reset limits).
                logger.warning("rate limit refused: bucket table full for %r", key)
                return False
    else:
        start, count = entry

    if count >= limit:
        BUCKET[key] = (start, count)
        logger.warning(
            "rate limit refused: identity=%r count=%d limit=%d window_start=%s",
            key, count, limit, start,
        )
        return False