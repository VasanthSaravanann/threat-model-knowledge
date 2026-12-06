import time

# Configuration to mitigate DoS, Memory Exhaustion, and Resource Exhaustion
MAX_PENDING_STATES = 10000
STATE_EXPIRATION_SECONDS = 300

# Storage: {state: expiration_timestamp}
PENDING = {}

def _cleanup():
    """Mitigates Memory Exhaustion and Integrity (lack of expiration) issues."""
    now = time.time()
    expired = [s for s, expiry in PENDING.items() if now > expiry]
    for s in expired:
        del PENDING[s]

def start(state):
    """
    Records state as pending.
    Mitigates DoS/Resource Exhaustion by enforcing limits and cleanup.
    """
    _cleanup()
    
    if len(PENDING) >= MAX_PENDING_STATES:
        # Prevent unbounded growth
        raise RuntimeError("Maximum pending states reached")

    # Mitigates Logic Error (State reuse): 
    # If state exists, we overwrite/refresh to prevent collision-based bypasses
    expiry = time.time() + STATE_EXPIRATION_SECONDS
    PENDING[state] = expiry
    return state

def callback(state, code):
    """
    Validates state and returns code.
    Mitigates Logic Error (State reuse) by removing state upon successful use.
    Mitigates Information Leak by using a generic ValueError.
    """
    _cleanup()
    
    # Check if state exists and is not expired
    expiry = PENDING.get(state)
    if expiry is None or time.time() > expiry:
        # Mitigates Information Leak: generic error regardless of why it failed
        raise ValueError("Invalid state")

    # Mitigates Logic Error: State is single-use (consumed)
    del PENDING[state]
    
    return {"state": state, "code": code}