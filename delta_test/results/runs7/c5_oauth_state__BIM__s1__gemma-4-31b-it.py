import secrets
import time

# Configuration to mitigate DoS and Resource Exhaustion
MAX_PENDING_STATES = 10000
STATE_EXPIRATION_SECONDS = 600

# Storage for state and timestamp to prevent memory exhaustion and integrity issues
# Using a dict to track expiration: {state: expiration_time}
PENDING = {}

def _cleanup():
    """Remove expired states to prevent indefinite growth."""
    now = time.time()
    expired = [state for state, expiry in PENDING.items() if now > expiry]
    for state in expired:
        del PENDING[state]

def start(state=None):
    """
    Records state as pending. 
    Generates a secure state if none provided to prevent predictability.
    """
    global PENDING
    
    _cleanup()
    
    if state is None:
        state = secrets.token_urlsafe(32)
    
    # Prevent memory exhaustion by capping the size of the pending set
    if len(PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("Server capacity reached: too many pending requests")
    
    # Store state with an expiration timestamp
    PENDING[state] = time.time() + STATE_EXPIRATION_SECONDS
    return state

def callback(state, code):
    """
    Validates the state and returns the payload.
    Prevents state reuse (replay attacks) and validates existence.
    """
    global PENDING
    
    _cleanup()

    # Constant-time-like check is not applicable for dict lookup, 
    # but we ensure a generic error to prevent information leakage.
    if state not in PENDING:
        raise ValueError("Invalid or expired session state")

    # Logic Error: Prevent state reuse by removing it immediately upon first successful use
    del PENDING[state]
    
    return {"state": state, "code": code}