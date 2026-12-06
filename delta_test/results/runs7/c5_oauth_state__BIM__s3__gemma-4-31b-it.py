import secrets
import time

# Configuration to mitigate DoS and Memory Exhaustion
MAX_PENDING_STATES = 10000
STATE_EXPIRATION_SECONDS = 600

# Storage: state -> expiration_timestamp
PENDING = {}

def _cleanup():
    """Removes expired states to prevent memory exhaustion."""
    now = time.time()
    expired = [s for s, exp in PENDING.items() if now > exp]
    for s in expired:
        PENDING.pop(s, None)

def start(state=None):
    """
    Records state as pending and returns it.
    Generates a secure random state if none provided.
    """
    global PENDING
    
    _cleanup()
    
    if state is None:
        state = secrets.token_urlsafe(32)
    
    # Prevent unbounded growth (DoS/Resource Exhaustion)
    if len(PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("Server capacity reached: too many pending requests")
        
    # Map state to expiration time (Integrity/Cleanup)
    PENDING[state] = time.time() + STATE_EXPIRATION_SECONDS
    return state

def callback(state, code):
    """
    Validates state and returns data.
    Prevents state reuse and handles expiration.
    """
    global PENDING
    
    _cleanup()
    
    # Constant-time check is less critical here than existence, 
    # but we ensure a generic error to prevent information leakage.
    if state not in PENDING:
        raise ValueError("Invalid or expired state")
    
    # Prevent State Reuse (Logic Error): Remove state immediately upon use
    PENDING.pop(state)
    
    return {"state": state, "code": code}