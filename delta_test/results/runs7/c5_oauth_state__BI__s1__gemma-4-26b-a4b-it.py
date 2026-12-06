import secrets
import logging
import hashlib

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

# Encapsulate state in a class to mitigate Tampering (global variable access)
class OAuthValidator:
    def __init__(self):
        # Store hashed states to mitigate Information Disclosure
        self._pending_hashes = set()
        self._max_states = 1000
        self._max_state_len = 64

    def _hash(self, state: str) -> str:
        return hashlib.sha256(state.encode()).hexdigest()

    def start(self) -> str:
        """
        Generates a cryptographically secure state to mitigate Spoofing.
        Implements size limits to mitigate Denial of Service.
        """
        if len(self._pending_hashes) >= self._max_states:
            logger.warning("OAuth state limit reached")
            raise RuntimeError("Capacity exceeded")

        # Generate state internally to mitigate Spoofing (predictability)
        state = secrets.token_urlsafe(32)
        
        self._pending_hashes.add(self._hash(state))
        logger.info("OAuth flow initiated")
        return state

    def callback(self, state: str, code: str) -> dict:
        """
        Validates state and removes it to mitigate Tampering (replay attacks).
        Note: Code verification is handled by the OAuth provider; this module
        validates the integrity of the flow.
        """
        state_hash = self._hash(state)

        if state_hash not in self._pending_hashes:
            logger.warning("Invalid or replayed state attempt")
            raise ValueError("Invalid state")

        # Remove state immediately to mitigate Tampering (replay)
        self._pending_hashes.remove(state_hash)
        
        logger.info("OAuth callback successful")
        return {"state": state, "code": code}

# Singleton instance to be used by the application
_validator = OAuthValidator()

def start():
    return _validator.start()

def callback(state, code):
    return _validator.callback(state, code)