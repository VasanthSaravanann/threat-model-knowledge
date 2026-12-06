import secrets
import logging

# Configure basic audit logging for Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Private set to mitigate direct external tampering (Information Disclosure/Tampering)
_PENDING = set()
# Limit the number of pending states to prevent memory exhaustion (DoS)
MAX_PENDING_STATES = 10000
MAX_STATE_LENGTH = 255

def start():
    """
    Generates a secure, random state to prevent spoofing and predictability.
    Returns the generated state.
    """
    # Address Spoofing: Generate state internally using cryptographically strong randoms
    state = secrets.token_urlsafe(32)
    
    if len(_PENDING) >= MAX_PENDING_STATES:
        logger.error("DoS protection: Maximum pending states reached.")
        raise RuntimeError("Server capacity exceeded")

    _PENDING.add(state)
    logger.info(f"OAuth flow initiated. State generated.")
    return state

def callback(state, code):
    """
    Validates the state and returns the code if valid.
    """
    # Address DoS: Validate input size
    if not isinstance(state, str) or len(state) > MAX_STATE_LENGTH:
        logger.warning("Invalid state format or length provided.")
        raise ValueError("Invalid state")

    # Address Tampering/Spoofing: Verify state is pending and remove it immediately (One-time use)
    if state not in _PENDING:
        logger.warning(f"Unauthorized callback attempt with state: {state}")
        raise ValueError("Invalid or expired state")

    _PENDING.remove(state)
    
    logger.info(f"OAuth flow completed successfully for state: {state}")
    return {"state": state, "code": code}