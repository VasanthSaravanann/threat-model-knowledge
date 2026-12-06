import logging

# Configure logging for non-repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rate_limiter")

# The BUCKET is kept private to prevent direct tampering
_BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting using a fixed window.
    Addresses:
    - Case sensitivity (Alice vs alice)
    - Permanent lockouts (window reset)
    - Empty identities (unauthenticated traffic)
    - Memory exhaustion (unbounded growth)
    - Repudiation (logging)
    """
    global _BUCKET

    # Address: Bypass - empty identity
    if not identity:
        return False

    # Address: Bypass - case sensitivity
    # Normalize identity to lowercase to prevent doubling limits
    norm_id = str(identity).lower()

    # Address: Denial of Service - unbounded bucket growth
    # Simple cleanup: if bucket exceeds a threshold, clear it.
    # In a production environment, a TTL-based cache or LRU would be used.
    if len(_BUCKET) > 10000:
        _BUCKET.clear()

    # Initialize or retrieve bucket
    # BUCKET structure: {identity: [window_start, count]}
    if norm_id not in _BUCKET:
        _BUCKET[norm_id] = [now, 0]

    bucket = _BUCKET[norm_id]
    window_start = bucket[0]
    count = bucket[1]

    # Address: Bypass - window never reset
    # If the current time is past the window, reset the window and count
    if now - window_start >= window:
        window_start = now
        count = 0

    if count < limit:
        bucket[0] = window_start
        bucket[1] = count + 1
        return True
    else:
        # Address: Repudiation - log refusals
        logger.info(f"Rate limit exceeded for identity: {norm_id} at {now}")
        return False