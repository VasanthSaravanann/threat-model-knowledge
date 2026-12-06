import logging

# Configure logging to address Repudiation threat
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rate_limiter")

# Use a private dictionary to reduce direct tampering risk
_BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting implementing a fixed window.
    Addresses threats: Case-sensitivity, Permanent Lockout, Empty Identities, and Unbounded Growth.
    """
    global _BUCKET

    # Address Bypass: Empty identity (unauthenticated traffic)
    # Treat empty/None identity as a specific blocked or restricted case
    if not identity:
        logger.warning(f"Request rejected: Missing identity at {now}")
        return False

    # Address Bypass: Case-sensitivity ('Alice' vs 'alice')
    # Normalize identity to lowercase to ensure consistent bucketing
    norm_id = str(identity).lower()

    # Address DoS: Unbounded growth
    # Periodically clear old entries if the bucket grows too large
    if len(_BUCKET) > 10000:
        _BUCKET = {k: v for k, v in _BUCKET.items() if now - v[0] < window}

    # Initialize or retrieve bucket
    # bucket = [window_start, count]
    bucket = _BUCKET.get(norm_id)

    if bucket is None:
        # First request for this identity
        _BUCKET[norm_id] = [now, 1]
        return True

    window_start, count = bucket

    # Address Bypass: Window reset
    # If the current time is past the window, reset the window and count
    if now - window_start >= window:
        _BUCKET[norm_id] = [now, 1]
        return True

    # Check if limit is exceeded within the current window
    if count < limit:
        bucket[1] += 1
        return True
    else:
        # Address Repudiation: Log refusals
        logger.info(f"Rate limit exceeded for identity: {norm_id} at {now}")
        return False