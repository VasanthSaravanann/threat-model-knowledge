BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed-window algorithm.
    Returns True if request is allowed, False otherwise.
    """
    # Fail closed: ensure basic input validity
    if identity is None or not isinstance(now, (int, float)):
        return False
    
    # Bound input size for identity to prevent memory exhaustion attacks
    if isinstance(identity, str) and len(identity) > 256:
        return False

    try:
        # Initialize or retrieve the bucket for the given identity
        # State: [window_start_timestamp, request_count]
        if identity not in BUCKET:
            BUCKET[identity] = [now, 0]

        state = BUCKET[identity]
        window_start = state[0]
        count = state[1]

        # Check if the current time has passed the current window
        if now - window_start >= window:
            # Reset window
            state[0] = now
            state[1] = 1
            return True

        # Check if request is within the limit
        if count < limit:
            state[1] += 1
            return True
        
        return False
    except Exception:
        # Fail closed on any unexpected error
        return False