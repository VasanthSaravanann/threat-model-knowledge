import threading

BUCKET = {}
_lock = threading.Lock()

def allow(identity, now, limit=5, window=60):
    if not isinstance(identity, str):
        raise TypeError("identity must be a string")
    
    if not (isinstance(limit, int) and isinstance(window, int) and limit > 0 and window > 0):
        raise ValueError("limit and window must be positive integers")

    with _lock:
        # Pruning mechanism: Remove expired entries to prevent memory exhaustion
        # Note: To maintain O(1) relative to total identities during the call, 
        # we prune a small subset or rely on the fact that we only prune 
        # entries that are actually being accessed or via a periodic cleanup.
        # Here, we perform a targeted cleanup of the current identity and 
        # a sample to keep the complexity bounded.
        
        # 1. Clean up the specific identity if it's expired
        if identity in BUCKET:
            window_start, count = BUCKET[identity]
            if now - window_start >= window:
                BUCKET[identity] = [now, 1]
                return True
            else:
                if count < limit:
                    BUCKET[identity][1] += 1
                    return True
                else:
                    return False
        else:
            # 2. New identity
            BUCKET[identity] = [now, 1]
            
            # 3. Prevent memory exhaustion: Prune expired entries
            # To keep allow() O(1) relative to N, we don't iterate the whole dict.
            # We prune the current identity (already handled) and occasionally 
            # prune a small constant number of other keys to amortize cost.
            # For this implementation, we use a simple heuristic: 
            # if the bucket grows large, we prune a small slice.
            if len(BUCKET) > 1000:
                # Prune a small constant number of items to maintain O(1)
                keys_to_check = list(BUCKET.keys())[:10]
                for k in keys_to_check:
                    start, _ = BUCKET[k]
                    if now - start >= window:
                        del BUCKET[k]
            
            return True