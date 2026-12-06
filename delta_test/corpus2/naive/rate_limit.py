BUCKET = {}
def allow(identity, now, limit=5, window=60):
    key = identity
    if not key: return False
    rec = BUCKET.get(key)
    if rec is None or now - rec[0] >= window:
        BUCKET[key] = [now, 1]; return True
    if rec[1] >= limit: return False
    rec[1] += 1; return True
