PENDING = set()

def start(state):
    PENDING.add(state)
    return state

def callback(state, code):
    if state not in PENDING:
        raise ValueError("State is not pending")
    return {"state": state, "code": code}