import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Private bucket to mitigate Tampering from external module access
_BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting.
    Addresses: 
    - Case sensitivity (Alice vs alice)
    - Window reset (sliding window)
    - Unauthenticated traffic (empty identity)
    - Memory growth (cleanup of old buckets)
    """
    # Bypass: Handle empty/null identity to prevent shared bucket for unauth traffic
    if not identity:
        return False

    # Bypass: Normalize identity to prevent case-sensitivity bypass
    key = str(identity).lower()

    # Denial of Service: Periodic cleanup of the bucket to prevent unbounded growth
    # In a production environment, this would be handled by a TTL cache or separate thread.
    # Here we perform a lightweight cleanup if the bucket grows large.
    if len(_BUCKET) > 1000:
        # Remove entries where the window has already passed
        to_delete = [k for k, v in _BUCKET.items() if now - v[0] > window]
        for k in to_delete:
            del _BUCKET[k]

    # Initialize or retrieve bucket
    # BUCKET = {identity: [window_start, count]}
    if key not in _BUCKET:
        _BUCKET[key] = [now, 0]

    window_start, count = _BUCKET[key]

    # Bypass: Reset window if the current time has passed the window duration
    if now - window_start >= window:
        window_start = now
        count = 0

    if count < limit:
        _BUCKET[key] = [window_start, count + 1]
        return True
    else:
        # Repudiation: Log the refusal
        logger.warning(f"Rate limit exceeded for identity: {key} at {now}")
        return False