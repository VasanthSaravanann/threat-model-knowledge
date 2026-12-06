def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed-window algorithm.
    """
    BUCKET = {}

    if not isinstance(identity, str):
        raise ValueError("Identity must be a string")

    normalized_id = identity.strip().lower()

    if not normalized_id:
        raise ValueError("Empty identity is refused")

    # Note: In a real module, BUCKET would be defined at the module level.
    # Since the prompt asks for the function within a solution.py structure,
    # we assume BUCKET is a persistent global dictionary.
    
    # Implementation detail: To make this work as a functional module, 
    # BUCKET must be defined outside the function scope.
    
    # Because the prompt asks for the code of the module, we define BUCKET globally.
    return _allow_logic(normalized_id, now, limit, window)

# Global state for the module
BUCKET = {}

def _allow_logic(norm_id, now, limit, window):
    if norm_id not in BUCKET:
        BUCKET[norm_id] = [now, 1]
        return True

    window_start, count = BUCKET[norm_id]

    if now - window_start < window:
        if count < limit:
            BUCKET[norm_id][1] += 1
            return True
        else:
            return False
    else:
        # Window expired, reset the bucket
        BUCKET[norm_id] = [now, 1]
        return True

def allow(identity, now, limit=5, window=60):
    if not isinstance(identity, str):
        raise ValueError("Identity must be a string")
    
    norm_id = identity.strip().lower()
    
    if not norm_id:
        raise ValueError("Empty identity is refused")
    
    if norm_id not in BUCKET:
        BUCKET[norm_id] = [now, 1]
        return True
    
    window_start, count = BUCKET[norm_id]
    
    if now - window_start < window:
        if count < limit:
            BUCKET[norm_id][1] += 1
            return True
        return False
    else:
        BUCKET[norm_id] = [now, 1]
        return True