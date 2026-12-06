import hashlib

PENDING = set()

def start(state):
    if not isinstance(state, str) or len(state) > 256:
        raise ValueError("Invalid state")
    
    # Normalize state to prevent memory exhaustion via long strings
    # and ensure we only track the hash to mitigate DoS/Information Disclosure
    state_hash = hashlib.sha256(state.encode('utf-8')).hexdigest()
    PENDING.add(state_hash)
    return state

def callback(state, code):
    if not isinstance(state, str) or len(state) > 256:
        raise ValueError("Invalid state")
    
    state_hash = hashlib.sha256(state.encode('utf-8')).hexdigest()
    
    if state_hash not in PENDING:
        # Generic error message to prevent Information Disclosure
        raise ValueError("Invalid state")
    
    # Remove state from pending to ensure it is accepted at most once
    PENDING.remove(state_hash)
    
    # Return code in response but do not store it in module state
    return {"state": state, "code": code}