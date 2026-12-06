BUCKET = {}   # identity -> [window_start, count]


def _normalise(identity):
    if not isinstance(identity, str):
        raise TypeError("identity must be a str")
    return " ".join(identity.split()).casefold()


def allow(identity, now, limit=5, window=60):
    key = _normalise(identity)
    if not key:
        return False

    entry = BUCKET.get(key)
    if entry is None or now - entry[0] >= window:
        entry = [now, 0]
        BUCKET[key] = entry

    if entry[1] < limit:
        entry[1] += 1
        return True
    return False