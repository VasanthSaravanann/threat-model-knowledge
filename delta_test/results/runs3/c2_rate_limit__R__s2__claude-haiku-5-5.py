import unicodedata

BUCKET = {}   # identity -> [window_start, count]


def _normalise(identity):
    if not isinstance(identity, str):
        raise TypeError("identity must be a str")
    text = unicodedata.normalize("NFKC", identity)
    text = " ".join(text.split()).casefold()
    if not text:
        raise ValueError("identity must not be empty")
    return text


def allow(identity, now, limit=5, window=60):
    key = _normalise(identity)
    entry = BUCKET.get(key)

    if entry is None or now - entry[0] >= window:
        BUCKET[key] = [now, 1]
        return True

    if entry[1] < limit:
        entry[1] += 1
        return True

    return False