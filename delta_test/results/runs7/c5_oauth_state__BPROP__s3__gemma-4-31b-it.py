import secrets

PENDING = set()

def start(state=None):
    global PENDING
    # Use a cryptographically secure random state if none provided to prevent spoofing/prediction
    if state is None:
        state = secrets.token_urlsafe(32)
    
    PENDING.add(state)
    return state

def callback(state, code):
    global PENDING
    # Check if state exists and remove it immediately to prevent reuse (anti-replay/spoofing)
    if state in PENDING:
        PENDING.remove(state)
        return {"state": state, "code": code}
    
    # Generic error message to prevent information disclosure via state leakage
    raise ValueError("Invalid request")