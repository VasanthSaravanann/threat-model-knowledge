import threading

BUCKET = {}
LOCK = threading.Lock()

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed-window algorithm.
    Addresses threat model by:
    1. Using a Lock to prevent race conditions (Concurrency).
    2. Validating inputs to prevent crashes/DoS (Input Validation).
    3. Pruning old identities to prevent memory exhaustion (Memory Leak).
    """
    if not isinstance(identity, (str, int, bytes)):
        return False
    
    if not isinstance(now, (int, float)) or not isinstance(limit, int) or not isinstance(window, int):
        return False

    if limit < 0 or window <= 0:
        return False

    with LOCK:
        # Periodic cleanup of expired buckets to prevent memory growth
        # In a production system, this would be a separate background thread
        # or triggered every N requests.
        if len(BUCKET) > 1000:
            expired = [k for k, v in BUCKET.items() if now - v[0] >= window]
            for k in expired:
                del BUCKET[k]

        if identity not in BUCKET:
            BUCKET[identity] = [now, 1]
            return True

        window_start, count = BUCKET[identity]

        if now - window_start >= window:
            BUCKET[identity] = [now, 1]
            return True
        
        if count < limit:
            BUCKET[identity][1] += 1
            return True
        
        return False