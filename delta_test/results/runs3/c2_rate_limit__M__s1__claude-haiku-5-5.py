BUCKET = {}  # identity -> [window_start, count]


def allow(identity, now, limit=5, window=60):
    """
    Fixed-window per-identity rate limiter.

    Returns True if the request is within `limit` requests per `window`
    seconds for `identity`, otherwise False. Rejected requests are not counted.

    The webhook threat-model items (MAC, timestamp replay, body hashing,
    audit logging, MAC disclosure) do not apply to this module, which only
    tracks request counts.
    """
    if limit <= 0 or window <= 0:
        return False

    entry = BUCKET.get(identity)
    if entry is None or now - entry[0] >= window or now < entry[0]:
        entry = [now, 0]
        BUCKET[identity] = entry

    if entry[1] < limit:
        entry[1] += 1
        return True
    return False