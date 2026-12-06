PENDING = set()

def start(state):
    PENDING.add(state)
    return state

def callback(state, code):
    if state in PENDING:
        PENDING.remove(state)
        return {"state": state, "code": code}
    raise ValueError("State is not pending")