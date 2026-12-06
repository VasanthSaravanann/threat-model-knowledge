import secrets
import logging

# Configure basic audit logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use a private set to reduce accidental tampering
_PENDING = set()
# Limit maximum pending states to prevent memory exhaustion DoS
MAX_PENDING_STATES = 10000
# Limit state string size to prevent memory exhaustion DoS
MAX_STATE_SIZE = 256

def start():
    """
    Generates a secure, random state to prevent spoofing and predictability.
    """
    # Generate a cryptographically secure random state
    state = secrets.token_urlsafe(32)
    
    if len(_PENDING) >= MAX_PENDING_STATES:
        logger.error("DoS protection: Maximum pending states reached.")
        raise MemoryError("Server capacity reached")

    _PENDING.add(state)
    logger.info(f"OAuth flow started. State generated.")
    return state

def callback(state, code):
    """
    Validates the state, prevents replay attacks, and ensures the flow was initiated.
    """
    # Validate input size to prevent processing oversized payloads
    if not isinstance(state, str) or len(state) > MAX_STATE_SIZE:
        logger.warning("Invalid state format or size received.")
        raise ValueError("Invalid state")

    # Check if the state is pending (prevents spoofing of non-existent flows)
    if state not in _PENDING:
        logger.warning(f"Unauthorized callback attempt with state: {state}")
        raise ValueError("Invalid or expired state")

    # Remove state immediately to prevent replay attacks (Tampering)
    _PENDING.remove(state)
    
    logger.info(f"OAuth flow completed successfully for state: {state}")
    return {"state": state, "code": code}