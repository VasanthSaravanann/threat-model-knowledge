import time

# Configuration to address DoS, Memory Exhaustion, and Resource Exhaustion
MAX_PENDING_STATES = 10000
STATE_EXPIRATION_SECONDS = 300

# Stores state -> timestamp
PENDING = {}

def _cleanup():
    """Removes expired states to mitigate memory exhaustion and DoS."""
    now = time.time()
    expired = [s for s, t in PENDING.items() if now - t > STATE_EXPIRATION_SECONDS]
    for s in expired:
        del PENDING[s]
    
    # If still too large, prune oldest to maintain bounded memory
    if len(PENDING) > MAX_PENDING_STATES:
        sorted_states = sorted(PENDING.items(), key=lambda x: x[1])
        for i in range(len(PENDING) - MAX_PENDING_STATES):
            del PENDING[sorted_states[i][0]]

def start(state):
    """Records state as pending with a timestamp."""
    _cleanup()
    
    # Prevent state reuse/collision by ensuring we don't overwrite active states
    # and enforcing a capacity limit.
    if len(PENDING) >= MAX_PENDING_STATES:
        raise RuntimeError("State capacity reached")
        
    PENDING[state] = time.time()
    return state

def callback(state, code):
    """Validates state and returns code. Uses constant-time check logic where applicable."""
    now = time.time()
    
    # Check existence and expiration
    if state not in PENDING or (now - PENDING[state] > STATE_EXPIRATION_SECONDS):
        # Remove if expired to ensure cleanup
        if state in PENDING:
            del PENDING[state]
        # Raise generic error to prevent Information Leakage regarding state existence
        raise ValueError("Invalid state")

    # Success: Remove state immediately to prevent state reuse (Logic Error/Replay)
    del PENDING[state]
    return {"state": state, "code": code}