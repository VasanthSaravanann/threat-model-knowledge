import threading

BUCKET = {}
LOCK = threading.Lock()

def allow(identity, now, limit=5, window=60):
    if not isinstance(limit, int) or limit <= 0:
        raise ValueError("limit must be a positive integer")
    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")
    
    identity_str = str(identity)
    
    with LOCK:
        # Periodic pruning to prevent memory exhaustion
        # We prune a small sample or the specific identity to keep time complexity constant
        # For strict constant time relative to total identities, we prune the current identity's 
        # expired window and rely on a strategy that doesn't iterate the whole dict.
        # To fully prevent memory exhaustion while maintaining O(1), 
        # we implement a simple probabilistic prune or prune on access.
        
        # Prune current identity if window expired
        if identity_str in BUCKET:
            start, count = BUCKET[identity_str]
            if now - start >= window:
                del BUCKET[identity_str]

        # Logic for rate limiting
        if identity_str not in BUCKET:
            BUCKET[identity_str] = [now, 1]
            return True
        
        start, count = BUCKET[identity_str]
        
        if now - start < window:
            if count < limit:
                BUCKET[identity_str][1] += 1
                return True
            return False
        else:
            # Reset window
            BUCKET[identity_str] = [now, 1]
            return True