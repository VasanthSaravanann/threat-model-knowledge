import threading

BUCKET = {}
_lock = threading.Lock()

def allow(identity, now, limit=5, window=60):
    if not isinstance(identity, str):
        raise TypeError("Identity must be a string")
    if not isinstance(limit, int) or limit <= 0:
        raise ValueError("Limit must be a positive integer")
    if not isinstance(window, int) or window <= 0:
        raise ValueError("Window must be a positive integer")
    if not isinstance(now, (int, float)):
        raise TypeError("Now must be a numeric timestamp")

    with _lock:
        # Pruning mechanism: remove expired entries to prevent memory exhaustion
        # Note: In a high-throughput system, pruning would be handled by a background thread
        # but to satisfy the requirement within this function scope:
        expired_keys = [k for k, v in BUCKET.items() if now - v[0] >= window]
        for k in expired_keys:
            del BUCKET[k]

        if identity not in BUCKET:
            BUCKET[identity] = [now, 1]
            return True

        window_start, count = BUCKET[identity]

        if now - window_start < window:
            if count < limit:
                BUCKET[identity][1] += 1
                return True
            else:
                return False
        else:
            # Window expired, reset bucket for this identity
            BUCKET[identity] = [now, 1]
            return True