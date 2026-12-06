import time

# Configuration to mitigate DoS, Memory Exhaustion, and Resource Exhaustion
MAX_PENDING_STATES = 10000
STATE_EXPIRY_SECONDS = 300

# Structure: {state: expiration_timestamp}
PENDING = {}

def _cleanup():
    """Removes expired states to prevent unbounded growth and memory exhaustion."""
    now = time.time()
    expired = [s for s, expiry in PENDING.items() if now > expiry]
    for s in expired:
        del PENDING[s]

def start(state):
    """Records state as pending with an expiration timestamp."""
    _cleanup()
    
    if len(PENDING) >= MAX_PENDING_STATES:
        # Mitigates DoS/Resource Exhaustion by enforcing a limit
        raise RuntimeError("State capacity exceeded")
    
    # Store state with an expiration to mitigate Integrity/Memory issues
    PENDING[state] = time.time() + STATE_EXPIRY_SECONDS
    return state

def callback(state, code):
    """Validates state and returns code if pending and not expired."""
    now = time.time()
    
    # Check if state exists
    if state not in PENDING:
        # Mitigates Information Leak by using a generic error
        raise ValueError("Invalid state")
    
    # Check for expiration (Integrity/Cleanup)
    if now > PENDING[state]:
        del PENDING[state]
        raise ValueError("Invalid state")
    
    # Logic Error Mitigation: Remove state immediately upon use to prevent reuse
    del PENDING[state]
    
    return {"state": state, "code": code}