import threading

BUCKET = {}
LOCK = threading.Lock()

def allow(identity, now, limit=5, window=60):
    global BUCKET
    
    # Validate identity to prevent potential injection or crash via unexpected types
    if identity is None:
        return False
    
    # Ensure identity is a hashable type for the dictionary
    try:
        key = hash(identity)
    except TypeError:
        return False

    with LOCK:
        # Cleanup old entries to prevent unbounded memory growth (DoS mitigation)
        # In a production system, this would be a background task or sampled
        if len(BUCKET) > 10000:
            current_time = now
            BUCKET = {k: v for k, v in BUCKET.items() if current_time - v[0] < window}

        state = BUCKET.get(key)

        if state is None or (now - state[0]) >= window:
            # Start new window
            BUCKET[key] = [now, 1]
            return True
        else:
            # Within window, check limit
            if state[1] < limit:
                state[1] += 1
                return True
            else:
                return False