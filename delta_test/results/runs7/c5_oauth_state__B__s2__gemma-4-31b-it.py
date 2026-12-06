import secrets

PENDING = set()
MAX_INPUT_LENGTH = 2048

def start(state=None):
    global PENDING
    if state is None:
        state = secrets.token_urlsafe(32)
    
    if isinstance(state, str) and len(state) <= MAX_INPUT_LENGTH:
        PENDING.add(state)
        return state
    
    raise ValueError("Invalid state provided")

def callback(state, code):
    global PENDING
    
    if not isinstance(state, str) or len(state) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid input")
        
    if not isinstance(code, str) or len(code) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid input")

    if state in PENDING:
        PENDING.remove(state)
        return {"state": state, "code": code}
    
    raise ValueError("Invalid or expired state")