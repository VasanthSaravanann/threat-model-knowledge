BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed window.
    """
    # Fail closed: ensure basic input types to prevent unexpected behavior
    if not isinstance(identity, (str, int, bytes)) or not isinstance(now, (int, float)):
        return False

    # Initialize or reset window
    if identity not in BUCKET:
        BUCKET[identity] = [now, 0]

    window_start, count = BUCKET[identity]

    # Check if the window has expired
    if now - window_start >= window:
        # Reset window and count
        BUCKET[identity] = [now, 1]
        return True

    # Increment count if within the current window
    if count < limit:
        BUCKET[identity][1] += 1
        return True

    # Limit exceeded
    return False