import secrets

PENDING = set()

def start(state=None):
    global PENDING
    if state is None:
        state = secrets.token_urlsafe(32)
    PENDING.add(state)
    return state

def callback(state, code):
    global PENDING
    if not state or state not in PENDING:
        raise ValueError("Invalid state")
    
    PENDING.remove(state)
    
    if not code:
        raise ValueError("Invalid code")
        
    return {"state": state, "code": code}