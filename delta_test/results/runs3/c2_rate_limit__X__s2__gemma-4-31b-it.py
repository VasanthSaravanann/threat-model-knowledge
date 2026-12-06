import logging

# Configure logging to prevent Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rate_limiter")

# BUCKET stores identity -> [window_start, count]
# To prevent DoS (unbounded growth), a real system would use a TTL cache or LRU.
# For this module, we implement a basic cleanup mechanism.
BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Per-identity rate limiting.
    Addresses threat model:
    - Case sensitivity: identity is normalized to lowercase.
    - Empty identity: treated as invalid/blocked to prevent shared allowance.
    - Window reset: count resets if current time exceeds window_start + window.
    - DoS: Basic size limit on BUCKET to prevent memory exhaustion.
    """
    global BUCKET

    # Address Bypass: Empty identity
    if not identity or not isinstance(identity, str):
        return False

    # Address Bypass: Case sensitivity ('Alice' vs 'alice')
    identity = identity.lower()

    # Address DoS: Prevent unbounded growth of the bucket table
    # If bucket is too large, clear it or prune (simplified for standard library)
    if len(BUCKET) > 10000:
        BUCKET.clear()

    # Initialize bucket if not present
    if identity not in BUCKET:
        BUCKET[identity] = [now, 0]

    window_start, count = BUCKET[identity]

    # Address Bypass: Reset window if expired
    if now - window_start >= window:
        window_start = now
        count = 0

    if count < limit:
        count += 1
        BUCKET[identity] = [window_start, count]
        return True
    else:
        # Address Repudiation: Log refusals
        logger.info(f"Rate limit exceeded for identity: {identity} at {now}")
        return False