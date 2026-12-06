BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Implements a fixed-window rate limiter.
    - identity: unique identifier for the requester
    - now: current timestamp (integer/float)
    - limit: max requests allowed per window
    - window: time window duration in seconds
    """
    # Fail closed: Deny if essential inputs are missing or invalid
    if identity is None or now is None:
        return False

    try:
        # Validate input types to prevent unexpected behavior
        if not isinstance(now, (int, float)) or not isinstance(limit, int) or not isinstance(window, int):
            return False
        
        # Bound input to prevent negative window/limit logic errors
        if window <= 0 or limit < 0:
            return False

        # Retrieve or initialize the bucket for the identity
        # BUCKET structure: { identity: [window_start, count] }
        state = BUCKET.get(identity)

        if state is None:
            # First request for this identity
            BUCKET[identity] = [now, 1]
            return True

        window_start, count = state

        # Check if the current request is outside the current window
        if now - window_start >= window:
            # Reset window
            BUCKET[identity] = [now, 1]
            return True
        else:
            # Within the same window, check if limit is reached
            if count < limit:
                BUCKET[identity][1] += 1
                return True
            else:
                # Limit exceeded
                return False

    except Exception:
        # Fail closed on any unexpected processing error
        return False