import secrets
import time

# Configuration to mitigate DoS and Resource Exhaustion
MAX_PENDING_STATES = 10000
STATE_TIMEOUT_SECONDS = 600

# Storage for pending states: {state: expiry_timestamp}
PENDING = {}

def _cleanup():
    """Remove expired states to prevent memory exhaustion."""
    now = time.time()
    expired = [s for s, exp in PENDING.items() if now > exp]
    for s in expired:
        del PENDING[s]

def start(state=None):
    """
    Records state as pending. 
    Generates a secure random state if none provided to prevent predictable state attacks.
    """
    global PENDING
    _cleanup()

    if state is None:
        state = secrets.token_urlsafe(32)

    if len(PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("Server capacity reached")

    # Store state with expiration to prevent indefinite growth
    PENDING[state] = time.time() + STATE_TIMEOUT_SECONDS
    return state

def callback(state, code):
    """
    Validates state and consumes it to prevent reuse (replay attacks).
    """
    global PENDING
    _cleanup()

    # Use a generic error to prevent information leakage about state existence
    error_msg = "Invalid or expired session"

    if state not in PENDING:
        raise ValueError(error_msg)

    # Check for expiration
    if time.time() > PENDING[state]:
        del PENDING[state]
        raise ValueError(error_msg)

    # Logic Error Mitigation: Consume the state immediately so it cannot be reused
    del PENDING[state]

    return {"state": state, "code": code}