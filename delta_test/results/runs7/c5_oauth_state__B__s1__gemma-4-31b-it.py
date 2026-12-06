import secrets

PENDING = set()
MAX_STATE_LENGTH = 128
MAX_CODE_LENGTH = 256

def start(state):
    if not isinstance(state, str) or len(state) > MAX_STATE_LENGTH:
        raise ValueError("Invalid state")
    PENDING.add(state)
    return state

def callback(state, code):
    if not isinstance(state, str) or len(state) > MAX_STATE_LENGTH:
        raise ValueError("Invalid request")
    if not isinstance(code, str) or len(code) > MAX_CODE_LENGTH:
        raise ValueError("Invalid request")
    
    if state not in PENDING:
        raise ValueError("Invalid state")
    
    PENDING.remove(state)
    return {"state": state, "code": code}