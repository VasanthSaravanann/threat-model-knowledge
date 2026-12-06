BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if not identity or not isinstance(identity, str):
        return False
    
    norm_id = "".join(identity.split()).lower()
    if not norm_id:
        return False

    if norm_id not in BUCKET:
        BUCKET[norm_id] = [now, 1]
        return True

    start, count = BUCKET[norm_id]

    if now - start >= window:
        BUCKET[norm_id] = [now, 1]
        return True

    if count < limit:
        BUCKET[norm_id][1] += 1
        return True

    return False