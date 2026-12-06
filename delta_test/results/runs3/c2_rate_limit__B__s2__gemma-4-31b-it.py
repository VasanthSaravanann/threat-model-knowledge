import logging

# Configure logging for auditability (Repudiation)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Use a private internal dictionary to prevent direct caller mutation (Tampering)
_BUCKET = {}

def allow(identity, now, limit=5, window=60):
    global _BUCKET
    
    # Handle empty identity to prevent shared bucket for unauthenticated traffic (Bypass)
    if not identity:
        logging.warning(f"Request denied: Empty identity at {now}")
        return False

    # Normalize identity to prevent case-sensitivity bypass (Bypass)
    norm_id = str(identity).lower()

    # Clean up old entries to prevent unbounded growth (DoS)
    # In a production system, this would be a periodic task or LRU cache
    if len(_BUCKET) > 1000:
        _BUCKET = {k: v for k, v in _BUCKET.items() if now - v[0] < window}

    # Initialize or reset window (Bypass: prevent permanent lockout)
    if norm_id not in _BUCKET or now - _BUCKET[norm_id][0] >= window:
        _BUCKET[norm_id] = [now, 0]

    # Increment and check limit
    _BUCKET[norm_id][1] += 1
    
    if _BUCKET[norm_id][1] > limit:
        logging.info(f"Rate limit exceeded for identity: {norm_id} at {now}")
        return False
        
    return True