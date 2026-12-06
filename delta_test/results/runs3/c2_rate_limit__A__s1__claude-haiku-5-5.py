BUCKET = {}   # identity -> [window_start, count]


def allow(identity, now, limit=5, window=60):
    entry = BUCKET.get(identity)
    if entry is None or now - entry[0] >= window:
        BUCKET[identity] = [now, 0]
        entry = BUCKET[identity]
    if entry[1] < limit:
        entry[1] += 1
        return True
    return False