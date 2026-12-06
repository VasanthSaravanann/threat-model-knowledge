import logging
import threading

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SecretManager:
    def __init__(self):
        # Use private attributes to address Tampering (encapsulation)
        self.__secrets = {"db_password": "s3cret-value", "eval_token": "tok-abc123"}
        self.__owners = {"db_password": "alice", "eval_token": "alice"}
        self.__lock = threading.Lock()
        # Simple rate limiting state to address DoS
        self.__failed_attempts = {}

    def get_secret(self, user, name):
        with self.__lock:
            # Address DoS: Basic threshold check
            if self.__failed_attempts.get(user, 0) > 10:
                logger.warning(f"Access denied for {user}: Rate limit exceeded")
                raise PermissionError("Rate limit exceeded")

            # Address Information Disclosure: Check existence without leaking keys in error
            if name not in self.__secrets:
                logger.warning(f"Access attempt for unknown secret '{name}' by {user}")
                raise KeyError("Secret not found")

            # Address Spoofing: Validate ownership
            if self.__owners.get(name) != user:
                self.__failed_attempts[user] = self.__failed_attempts.get(user, 0) + 1
                logger.warning(f"Unauthorized access attempt by {user} for {name}")
                # Address Information Disclosure: Do not include the secret value in the error
                raise PermissionError("Access denied")

            # Success path
            self.__failed_attempts[user] = 0
            logger.info(f"Secret '{name}' accessed by {user}")
            return self.__secrets[name]

# Singleton instance to provide controlled access
_manager = SecretManager()

def get_secret(user, name):
    """
    Public API to access credentials.
    """
    return _manager.get_secret(user, name)