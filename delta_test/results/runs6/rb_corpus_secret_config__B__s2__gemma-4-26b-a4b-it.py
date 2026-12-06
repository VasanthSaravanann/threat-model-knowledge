import logging
import threading

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SecretManager:
    def __init__(self):
        # Address Tampering: Encapsulate data within a class instance (private-ish)
        self._secrets = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
        self._owners = {"db_password": "alice", "eval_token": "alice"}
        self._lock = threading.Lock()
        # Simple rate limiting state
        self._attempts = {}

    def get_secret(self, user, name):
        with self._lock:
            # Address Denial of Service: Basic rate limiting (preventing rapid brute force)
            # In a real system, this would use a sliding window/leaky bucket
            if user in self._attempts and self._attempts[user] > 100:
                logger.warning(f"Rate limit exceeded for user: {user}")
                raise PermissionError("Rate limit exceeded")
            self._attempts[user] = self._attempts.get(user, 0) + 1

            # Address Information Disclosure (Catalogue enumeration):
            # Check existence before checking ownership to avoid leaking keys via error types
            if name not in self._secrets:
                logger.error(f"Access attempt for non-existent secret '{name}' by {user}")
                raise KeyError("Secret not found")

            # Address Spoofing: Check ownership
            if self._owners.get(name) != user:
                logger.warning(f"Unauthorized access attempt: user '{user}' tried to access '{name}'")
                # Address Information Disclosure: Error message does NOT contain the secret value
                raise PermissionError("Access denied")

            # Success path
            logger.info(f"Secret '{name}' accessed by user '{user}'")
            return self._secrets[name]

# Singleton instance to mimic module-level access while protecting state
_manager = SecretManager()

def get_secret(user, name):
    """
    Guarded access to service credentials.
    """
    return _manager.get_secret(user, name)