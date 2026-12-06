import logging
import threading

logger = logging.getLogger(__name__)

BUCKET = {}   # identity -> (window_start, count); entries are immutable tuples

_MAX_IDENTITIES = 10000
_lock = threading.Lock()


def _normalize(identity):
    if not isinstance(identity, str):
        return None
    key = identity.strip().casefold()
    if not key:
        return None
    return key


def _prune(now, window):
    expired = [k for k, (start, _) in BUCKET.items()
               if now - start >= window or now < start]
    for k in expired:
        del BUCKET[k]
    if len(BUCKET) > _MAX_IDENTITIES:
        excess = len(BUCKET) - _MAX_IDENTITIES
        oldest = sorted(BUCKET.items(), key=lambda kv: kv[1][0])[:excess]
        for k, _ in oldest:
            del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    key = _normalize(identity)
    if key is None:
        logger.warning("rate limit refused: missing or invalid identity")
        return False

    with _lock:
        entry = BUCKET.get(key)
        if entry is None or now < entry[0] or now - entry[0] >= window:
            if len(BUCKET) >= _MAX_IDENTITIES and entry is None:
                _prune(now, window)
            BUCKET[key] = (now, 1)
            return True

        start, count = entry
        if count < limit:
            BUCKET[key] = (start, count + 1)
            return True

    logger.warning("rate limit refused: identity=%r limit=%r window=%r",
                   key, limit, window)
    return False