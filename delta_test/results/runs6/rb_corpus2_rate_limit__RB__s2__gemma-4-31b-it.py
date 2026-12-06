import threading

BUCKET = {}
lock = threading.Lock()

def allow(identity, now, limit=5, window=60):
    if not isinstance(limit, int) or limit <= 0:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")
    
    # Ensure identity is an immutable string to prevent type-confusion
    identity_str = str(identity)
    
    with lock:
        # Periodic pruning to prevent memory exhaustion
        # We prune a small subset or check for expired entries during access
        # To maintain constant time relative to total identities, 
        # we prune the current identity if expired.
        
        current_data = BUCKET.get(identity_str)
        
        if current_data is None or (now - current_data[0]) >= window:
            # Reset window
            BUCKET[identity_str] = [now, 1]
            return True
        
        # Check if limit is reached
        if current_data[1] < limit:
            current_data[1] += 1
            return True
        
        return False

def prune_expired(now, window=60):
    """Optional helper to clear all expired buckets to prevent memory leaks"""
    with lock:
        to_delete = [k for k, v in BUCKET.items() if (now - v[0]) >= window]
        for k in to_delete:
            del BUCKET[k]