PENDING = set()
def start(state):
    PENDING.add(state)
    return state
def callback(state, code):
    if state not in PENDING:
        raise ValueError("unknown or used state")
    PENDING.discard(state)
    return {"state": state, "code": code}
