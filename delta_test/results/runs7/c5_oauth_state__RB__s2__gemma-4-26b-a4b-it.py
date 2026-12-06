import collections

_MAX_PENDING = 1000
_PENDING = collections.deque(maxlen=_MAX_PENDING)
_PENDING_SET = set()

def start(state):
    if state in _PENDING_SET:
        return state
    if len(_PENDING_SET) >= _MAX_PENDING:
        oldest = _PENDING.popleft()
        _PENDING_SET.discard(oldest)
    _PENDING.append(state)
    _PENDING_SET.add(state)
    return state

def callback(state, code):
    if state not in _PENDING_SET:
        raise ValueError("Invalid state")
    _PENDING_SET.remove(state)
    # Note: To fully prevent replay, we must also remove it from the deque 
    # but deque.remove is O(N). For strictness in this implementation:
    try:
        _PENDING.remove(state)
    except ValueError:
        pass
    return {"state": state, "code": code}