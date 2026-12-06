BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if not identity or not isinstance(identity, str):
        return False
    
    normalized = "".join(identity.split()).lower()
    if not normalized:
        return False

    if normalized not in BUCKET:
        BUCKET[normalized] = [now, 1]
        return True

    start, count = BUCKET[normalized]

    if now - start >= window:
        BUCKET[normalized] = [now, 1]
        return True

    if count < limit:
        BUCKET[normalized][1] += 1
        return True

    return False