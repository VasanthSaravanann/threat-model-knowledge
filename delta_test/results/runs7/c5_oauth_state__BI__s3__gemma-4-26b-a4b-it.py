import secrets
import logging
import hashlib

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Use a dictionary to map hashed states to their usage status to address Information Disclosure
# and facilitate removal to address Replay/Tampering.
# In a production environment, this should be a persistent, size-limited store (e.g., Redis).
_PENDING = {}

# Constants for DoS mitigation
MAX_PENDING_STATES = 1000
MAX_STATE_LENGTH = 128

def _hash_state(state: str) -> str:
    """Hashes the state to prevent plaintext exposure in memory."""
    return hashlib.sha256(state.encode()).hexdigest()

def start(state: str = None) -> str:
    """
    Generates/validates a state and records it.
    Addresses Spoofing (generates state) and DoS (limits size/count).
    """
    # Address Spoofing: Generate state if not provided to ensure unpredictability
    if state is None:
        state = secrets.token_urlsafe(32)
    
    # Address DoS: Validate input constraints
    if len(state) > MAX_STATE_LENGTH:
        raise ValueError("State too long")
    
    if len(_PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("State capacity exceeded")

    state_hash = _hash_state(state)
    _PENDING[state_hash] = True
    
    logger.info("OAuth flow initiated")
    return state

def callback(state: str, code: str) -> dict:
    """
    Validates the state and returns the code.
    Addresses Tampering (removes state), Spoofing, and Replay.
    """
    state_hash = _hash_state(state)
    
    # Address Tampering/Replay: Check existence and immediately remove
    if state_hash not in _PENDING:
        logger.warning("Invalid or replayed state attempted")
        raise ValueError("Invalid state")
    
    del _PENDING[state_hash]
    
    # Note: Elevation of Privilege (verifying code ownership) is typically 
    # handled by the backend exchanging the code for a token with the provider,
    # not within this state validation module.
    
    logger.info("OAuth callback validated")
    return {"state": state, "code": code}