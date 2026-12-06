import threading

BUCKET = {}
LOCK = threading.Lock()

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed-window algorithm.
    Addresses potential Race Conditions via a global lock.
    Addresses Memory Exhaustion by pruning expired buckets.
    """
    global BUCKET
    
    # Input validation to prevent type-based crashes or logic errors
    if not isinstance(identity, (str, int, bytes)):
        return False
    
    with LOCK:
        # Memory Management: Prune old entries to prevent unbounded growth
        # In a high-traffic system, this could be moved to a background thread
        # or sampled, but here it ensures the bucket doesn't grow indefinitely.
        cutoff = now - window
        expired_keys = [k for k, v in BUCKET.items() if v[0] <= cutoff]
        for k in expired_keys:
            del BUCKET[k]

        if identity not in BUCKET:
            BUCKET[identity] = [now, 1]
            return True
        
        window_start, count = BUCKET[identity]
        
        # Window has expired: reset window and count
        if now - window_start >= window:
            BUCKET[identity] = [now, 1]
            return True
        
        # Within window: check limit
        if count < limit:
            BUCKET[identity][1] += 1
            return True
        
        return False