import logging
import math
import threading

_log = logging.getLogger(__name__)

BUCKET = {}   # identity -> [window_start, count]

MAX_IDENTITIES = 10000
_LOCK = threading.Lock()


def _normalize(identity):
    if not isinstance(identity, str):
        return None
    ident = identity.strip().casefold()
    return ident or None


def _prune(now, window):
    expired = [k for k, v in BUCKET.items() if now - v[0] >= window]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    if not isinstance(now, (int, float)) or not math.isfinite(now):
        raise ValueError("now must be a finite number")
    if not isinstance(limit, int) or limit < 0:
        raise ValueError("limit must be a non-negative integer")
    if not isinstance(window, (int, float)) or not math.isfinite(window) or window <= 0:
        raise ValueError("window must be a positive finite number")

    key = _normalize(identity)
    if key is None:
        _log.warning("rate limit refused: missing or invalid identity")
        return False

    with _LOCK:
        entry = BUCKET.get(key)

        if entry is None:
            if len(BUCKET) >= MAX_IDENTITIES:
                _prune(now, window)
            if len(BUCKET) >= MAX_IDENTITIES:
                _log.warning("rate limit refused: bucket table full, identity=%r", key)
                return False
            entry = [now, 0]
            BUCKET[key] = entry
        elif now - entry[0] >= window or now < entry[0]:
            # Window expired (or clock moved backwards): start a new window.
            entry[0] = now
            entry[1] = 0

        if entry[1] < limit:
            entry[1] += 1
            return True

        _log.warning(
            "rate limit refused: identity=%r count=%d limit=%d window=%s",
            key, entry[1], limit, window,
        )
        return False