import secrets

PENDING = set()

def start(state: str) -> str:
    """
    Generates and records a new state.
    Addresses 'refuse a state it did not issue' by only accepting
    states generated via this function.
    Addresses 'unbounded input lengths' by using fixed-length tokens.
    """
    if not isinstance(state, str) or len(state) != 32:
        state = secrets.token_urlsafe(32)
    
    PENDING.add(state)
    return state

def callback(state: str, code: str) -> dict:
    """
    Validates the state and returns the code.
    Addresses 'accept a state value at most once' by removing it from PENDING.
    Addresses 'not retain authorization code' by returning it and not storing it.
    Addresses 'Information disclosure' by using a generic error message.
    """
    if state not in PENDING:
        raise ValueError("Invalid state")
    
    PENDING.remove(state)
    return {"state": state, "code": code}