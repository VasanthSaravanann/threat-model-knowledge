import secrets

PENDING = set()

def start(state: str) -> str:
    if not isinstance(state, str) or not state:
        state = secrets.token_urlsafe(32)
    PENDING.add(state)
    return state

def callback(state: str, code: str) -> dict:
    if state not in PENDING:
        raise ValueError("Invalid state")
    
    PENDING.remove(state)
    
    if not isinstance(code, str) or not code:
        raise ValueError("Invalid code")
        
    return {"state": state, "code": code}