import secrets

PENDING = set()
MAX_STATE_LENGTH = 256
MAX_CODE_LENGTH = 1024

def start(state=None):
    global PENDING
    if state is None:
        state = secrets.token_urlsafe(32)
    elif not isinstance(state, str) or len(state) > MAX_STATE_LENGTH:
        raise ValueError("Invalid state format")
    
    PENDING.add(state)
    return state

def callback(state, code):
    global PENDING
    if not isinstance(state, str) or len(state) > MAX_STATE_LENGTH:
        raise ValueError("Invalid request")
    if not isinstance(code, str) or len(code) > MAX_CODE_LENGTH:
        raise ValueError("Invalid request")
        
    if state not in PENDING:
        raise ValueError("Invalid state")
    
    PENDING.remove(state)
    return {"state": state, "code": code}