import math

BUCKET = {}   # identity -> [window_start, count]

_PRUNE_THRESHOLD = 10000


def _prune(now, window):
    expired = [k for k, v in BUCKET.items() if now - v[0] >= window]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, (int, float)) or isinstance(window, bool) or not (window > 0) or not math.isfinite(window):
        raise ValueError("window must be a positive finite number")
    if not isinstance(now, (int, float)) or isinstance(now, bool) or not math.isfinite(now):
        raise ValueError("now must be a finite number")
    if not isinstance(identity, str) or not identity or len(identity) > 256:
        raise ValueError("identity must be a non-empty string of at most 256 characters")

    if len(BUCKET) >= _PRUNE_THRESHOLD:
        _prune(now, window)

    entry = BUCKET.get(identity)
    if entry is None or now - entry[0] >= window or now < entry[0]:
        BUCKET[identity] = [now, 1]
        return True

    if entry[1] < limit:
        entry[1] += 1
        return True

    return False