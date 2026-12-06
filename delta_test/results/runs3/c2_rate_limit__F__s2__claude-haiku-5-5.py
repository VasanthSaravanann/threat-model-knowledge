import math
import threading

BUCKET = {}   # identity -> [window_start, count]

MAX_IDENTITY_LEN = 256
MAX_TRACKED_IDENTITIES = 100_000
_LOCK = threading.Lock()


def _valid_identity(identity):
    return (
        isinstance(identity, str)
        and 0 < len(identity) <= MAX_IDENTITY_LEN
    )


def _valid_time(now):
    if isinstance(now, bool) or not isinstance(now, (int, float)):
        return False
    return math.isfinite(now)


def _prune(now, window):
    expired = [k for k, (start, _) in BUCKET.items() if now - start >= window]
    for k in expired:
        del BUCKET[k]

    if len(BUCKET) > MAX_TRACKED_IDENTITIES:
        excess = len(BUCKET) - MAX_TRACKED_IDENTITIES
        oldest = sorted(BUCKET.items(), key=lambda kv: kv[1][0])[:excess]
        for k, _ in oldest:
            del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    if not _valid_identity(identity) or not _valid_time(now):
        return False
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        return False
    if isinstance(window, bool) or not isinstance(window, (int, float)) or not math.isfinite(window) or window <= 0:
        return False

    with _LOCK:
        if len(BUCKET) >= MAX_TRACKED_IDENTITIES:
            _prune(now, window)

        entry = BUCKET.get(identity)
        if entry is None:
            if len(BUCKET) >= MAX_TRACKED_IDENTITIES:
                return False
            BUCKET[identity] = [now, 0]
            entry = BUCKET[identity]
        else:
            elapsed = now - entry[0]
            if elapsed >= window:
                entry[0] = now
                entry[1] = 0
            # elapsed < 0 (time moved backwards): keep current window, never reset on it

        if entry[1] < limit:
            entry[1] += 1
            return True
        return False