import logging
import math
import unicodedata

BUCKET = {}  # identity -> (window_start, count); tuples are immutable so values cannot be edited in place
MAX_BUCKETS = 10000

_logger = logging.getLogger(__name__)


def _normalize(identity):
    if not isinstance(identity, str):
        return None
    key = unicodedata.normalize("NFKC", identity).strip().casefold()
    return key or None


def _valid_entry(entry):
    if not isinstance(entry, tuple) or len(entry) != 2:
        return False
    start, count = entry
    if isinstance(start, bool) or isinstance(count, bool):
        return False
    if not isinstance(start, (int, float)) or not isinstance(count, int):
        return False
    return math.isfinite(start) and count >= 0


def _prune_expired(now, window):
    expired = [
        k for k, (start, _) in BUCKET.items()
        if now - start >= window
    ]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):