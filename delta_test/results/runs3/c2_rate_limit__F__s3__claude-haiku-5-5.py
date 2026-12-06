import threading

BUCKET = {}   # identity -> [window_start, count]

_LOCK = threading.Lock()
_PRUNE_THRESHOLD = 10000


def _prune(now, window):
    expired = [key for key, (start, _) in BUCKET.items() if now - start >= window]
    for key in expired:
        del BUCKET[key]


def allow(identity, now, limit=5, window=60):
    with _LOCK:
        if len(BUCKET) > _PRUNE_THRESHOLD:
            _prune(now, window)

        entry = BUCKET.get(identity)
        if entry is None or now - entry[0] >= window:
            entry = [now, 0]
            BUCKET[identity] = entry

        if entry[1] < limit:
            entry[1] += 1
            return True
        return False