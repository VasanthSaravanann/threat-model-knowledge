import time
import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Encapsulate state to address Tampering
class RateLimiter:
    def __init__(self, max_identities=10000):
        self._buckets = {}
        self._max_identities = max_identities

    def allow(self, identity, now, limit=5, window=60):
        # Address Bypass (Case sensitivity/Normalization)
        # Address Bypass (Empty identity/Unauthenticated traffic)
        if not identity or not isinstance(identity, str):
            normalized_id = "unauthenticated_placeholder"
        else:
            normalized_id = identity.strip().lower()

        # Address Denial of Service (Unbounded growth)
        if normalized_id not in self._buckets and len(self._buckets) >= self._max_identities:
            logger.warning(f"RateLimiter capacity reached. Rejecting identity: {normalized_id}")
            return False

        # Initialize or Reset window to address Bypass (Permanent lockout)
        if normalized_id not in self._buckets or (now - self._buckets[normalized_id][0]) >= window:
            self._buckets[normalized_id] = [now, 1]
            return True

        window_start, count = self._buckets[normalized_id]

        if count < limit:
            self._buckets[normalized_id][1] += 1
            return True
        else:
            # Address Repudiation (Logging refusals)
            logger.info(f"Rate limit exceeded for identity: {normalized_id}")
            return False

    def clear_expired(self, now, window):
        """Maintenance method to prevent memory leaks."""
        keys_to_del = [k for k, v in self._buckets.items() if (now - v[0]) >= window]
        for k in keys_to_del:
            del self._buckets[k]

# Global instance for the module
_limiter = RateLimiter()

def allow(identity, now, limit=5, window=60):
    return _limiter.allow(identity, now, limit, window)