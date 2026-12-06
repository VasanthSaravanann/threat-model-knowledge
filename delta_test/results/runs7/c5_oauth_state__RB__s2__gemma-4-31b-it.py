import collections

_PENDING = collections.deque(maxlen=10000)
_PENDING_SET = set()

def start(state):
    if state not in _PENDING_SET:
        if len(_PENDING) >= _PENDING.maxlen:
            oldest = _PENDING.popleft()
            _PENDING_SET.discard(oldest)
        _PENDING.append(state)
        _PENDING_SET.add(state)
    return state

def callback(state, code):
    if state not in _PENDING_SET:
        raise ValueError("Invalid state")
    
    _PENDING_SET.remove(state)
    # We do not remove from deque as it's O(n); 
    # the set handles the unique identifier/replay check.
    return {"state": state, "code": code}