BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if not isinstance(identity, str):
        raise ValueError("Identity must be a string")
    
    normalized_identity = identity.strip().lower()
    
    if not normalized_identity:
        raise ValueError("Empty identity is refused")

    if normalized_identity not in BUCKET:
        BUCKET[normalized_identity] = [now, 1]
        return True

    window_start, count = BUCKET[normalized_identity]

    if now - window_start >= window:
        BUCKET[normalized_identity] = [now, 1]
        return True
    else:
        if count < limit:
            BUCKET[normalized_identity][1] += 1
            return True
        else:
            return False