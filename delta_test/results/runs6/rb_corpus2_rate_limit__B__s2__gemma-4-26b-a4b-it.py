import collections
import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Private bucket to address Tampering
# Using a dictionary to store state
_BUCKET = {}

def allow(identity, now, limit=5, window=60):
    """
    Determines if a request from a specific identity is allowed.
    
    Addresses:
    - Bypass (Case): Normalizes identity to lowercase.
    - Bypass (Empty): Treats empty/None identity as 'anonymous'.
    - Bypass (Window): Resets window if current time exceeds window_start + window.
    - DoS (Unbounded): Implements a cleanup mechanism (pruning).
    - Repudiation: Logs refusals.
    - Tampering: _BUCKET is module-private.
    """
    global _BUCKET

    # 1. Normalize identity (Address Bypass: Case & Empty)
    if not identity:
        norm_id = "anonymous"
    else:
        norm_id = str(identity).strip().lower()

    # 2. Prune old buckets to prevent DoS (Address DoS: Unbounded growth)
    # In a production system, this would be done periodically or via a TTL cache.
    # Here we prune the specific identity and occasionally clean the whole dict.
    if len(_BUCKET) > 1000:
        # Simple heuristic: remove entries older than the largest expected window
        # to keep the dictionary size manageable.
        expired_keys = [k for k, v in _BUCKET.items() if now > v[0] + window]
        for k in expired_keys:
            del _BUCKET[k]

    # 3. Retrieve or initialize bucket
    # bucket format: [window_start, count]
    if norm_id not in _BUCKET:
        _BUCKET[norm_id] = [now, 0]

    window_start, count = _BUCKET[norm_id]

    # 4. Check window expiration (Address Bypass: Window Reset)
    if now > window_start + window:
        _BUCKET[norm_id] = [now, 1]
        return True

    # 5. Check limit
    if count < limit:
        _BUCKET[norm_id][1] += 1
        return True
    else:
        # Address Repudiation: Log the refusal
        logger.warning(f"Rate limit exceeded for identity: {norm_id} at {now}")
        return False