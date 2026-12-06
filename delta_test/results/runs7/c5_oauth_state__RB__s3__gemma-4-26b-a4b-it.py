import collections

class _StateStore:
    def __init__(self, max_size=1000):
        self._max_size = max_size
        self._pending = collections.OrderedDict()

    def add(self, state):
        if len(self._pending) >= self._max_size:
            self._pending.popitem(last=False)
        self._pending[state] = True

    def validate_and_remove(self, state):
        if state in self._pending:
            del self._pending[state]
            return True
        return False

_store = _StateStore()

def start(state):
    _store.add(state)
    return state

def callback(state, code):
    if _store.validate_and_remove(state):
        return {"state": state, "code": code}
    raise ValueError("Invalid state")