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
        raise ValueError("Invalid or expired state")
    
    _PENDING_SET.remove(state)
    # Remove from deque to prevent memory leak/stale data
    try:
        _PENDING.remove(state)
    except ValueError:
        pass
        
    return {"state": state, "code": code}