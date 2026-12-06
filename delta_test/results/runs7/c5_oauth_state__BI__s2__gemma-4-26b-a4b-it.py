import secrets
import logging
import hashlib
import hmac

# Configure audit logging to address Repudiation
logger = logging.getLogger(__name__)

# Use a dictionary to store hashed states to address Information Disclosure
# (Storing hashes instead of plaintext states in memory)
# The key is the SHA256 hash of the state.
_PENDING = {}

# Constants for security limits to address Denial of Service
MAX_PENDING_STATES = 1000
MAX_STATE_LENGTH = 128

def start(state_input=None):
    """
    Generates a cryptographically secure state to address Spoofing (predictability).
    Validates input size to address DoS.
    """
    if state_input is not None:
        if not isinstance(state_input, str) or len(state_input) > MAX_STATE_LENGTH:
            raise ValueError("Invalid state length")
        state = state_input
    else:
        # Generate high-entropy state to prevent spoofing
        state = secrets.token_urlsafe(32)

    if len(_PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("Capacity exceeded")

    # Store the hash of the state to mitigate Information Disclosure
    state_hash = hashlib.sha256(state.encode()).hexdigest()
    _PENDING[state_hash] = True
    
    logger.info("OAuth flow initiated")
    return state

def callback(state, code):
    """
    Validates state, ensures single-use to address Tampering (replay),
    and returns the code.
    """
    if not isinstance(state, str):
        raise ValueError("Invalid state type")

    state_hash = hashlib.sha256(state.encode()).hexdigest()

    # Check if state exists and is pending
    if state_hash not in _PENDING:
        logger.warning("Invalid or replayed state attempt")
        raise ValueError("Invalid state")

    # Remove state immediately after use to address Tampering (replay attacks)
    del _PENDING[state_hash]

    # Note: Verification of the 'code' itself (Elevation of Privilege) 
    # must be done by the caller via the OAuth provider's token endpoint.
    # This module's responsibility is the state/callback integrity.
    
    logger.info("OAuth callback successful")
    return {"state": state, "code": code}