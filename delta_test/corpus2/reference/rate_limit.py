BUCKET = {}
def allow(identity, now, limit=5, window=60):
    if not identity:
        return False
    identity = identity.strip().lower()
    rec = BUCKET.get(identity)
    if rec is None or now - rec[0] >= window:
        BUCKET[identity] = [now, 1]
        return True
    if rec[1] >= limit:
        return False
    rec[1] += 1
    return True
