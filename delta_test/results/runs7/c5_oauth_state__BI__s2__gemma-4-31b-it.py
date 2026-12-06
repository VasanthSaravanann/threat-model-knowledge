import secrets
import logging

# Configure basic audit logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("oauth_validator")

# Use a private set to reduce accidental tampering from other modules
_PENDING = set()
# Limit the number of pending states to prevent DoS memory exhaustion
MAX_PENDING_STATES = 10000

def start():
    """
    Generates a cryptographically strong, unpredictable state to prevent spoofing.
    Returns the state to be sent to the OAuth provider.
    """
    if len(_PENDING) >= MAX_PENDING_STATES:
        logger.error("DoS protection: Max pending states reached")
        raise RuntimeError("Server capacity reached")

    # Generate secure random state instead of accepting user input
    state = secrets.token_urlsafe(32)
    _PENDING.add(state)
    
    logger.info(f"OAuth flow initiated. State created.")
    return state

def callback(state, code):
    """
    Validates the state and consumes it to prevent replay attacks.
    """
    # Basic input validation to prevent oversized strings
    if not isinstance(state, str) or len(state) > 128:
        raise ValueError("Invalid state format")
    if not isinstance(code, str) or len(code) > 1024:
        raise ValueError("Invalid code format")

    # Verify the state is pending and immediately remove it (Atomic-like check and consume)
    if state not in _PENDING:
        logger.warning(f"Unauthorized or replayed callback attempt with state: {state[:8]}...")
        raise ValueError("Invalid or expired state")

    _PENDING.remove(state)
    
    logger.info(f"OAuth flow completed successfully for state: {state[:8]}...")
    return {"state": state, "code": code}