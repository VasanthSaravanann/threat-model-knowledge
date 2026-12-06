import secrets

PENDING = set()

def start(state=None):
    """
    Generates a cryptographically strong state if none provided,
    records it as pending, and returns it.
    """
    if state is None:
        state = secrets.token_urlsafe(32)
    
    PENDING.add(state)
    return state

def callback(state, code):
    """
    Validates that the state was pending and consumes it to prevent reuse.
    """
    if state is None or state not in PENDING:
        # Generic error to prevent information disclosure via state leakage
        raise ValueError("Invalid session state")
    
    # Remove state immediately to prevent spoofing/replay attacks (I1, Repudiation)
    PENDING.remove(state)
    
    # Return only the required data; code is not stored in PENDING (I3)
    return {"state": state, "code": code}