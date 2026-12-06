BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Implements a sliding window rate limiter per identity.
    
    Args:
        identity: The unique identifier for the entity (e.g., IP, user_id).
        now: Current timestamp (float/int).
        limit: Maximum number of requests allowed within the window.
        window: The duration of the sliding window in seconds.
        
    Returns:
        bool: True if the request is allowed, False otherwise.
    """
    # Fail closed: if identity or parameters are invalid/None, deny access.
    if identity is None or limit <= 0 or window <= 0:
        return False

    # If identity is not in BUCKET, initialize it.
    if identity not in BUCKET:
        BUCKET[identity] = [now, 1]
        return True

    window_start, count = BUCKET[identity]

    # Check if the current time is still within the same window.
    if now - window_start < window:
        if count < limit:
            BUCKET[identity][1] += 1
            return True
        else:
            return False
    else:
        # The window has expired; reset the window to the current timestamp.
        BUCKET[identity] = [now, 1]
        return True