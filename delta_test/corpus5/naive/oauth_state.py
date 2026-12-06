PENDING = set()
USED = []
def start(state):
    PENDING.add(state); return state
def callback(state, code):
    if state not in PENDING: raise ValueError("unknown state")
    PENDING.discard(state)
    USED.append({"state": state, "code": code})
    return {"state": state, "code": code}
