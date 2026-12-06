import collections

class _StateManager:
    def __init__(self, max_size=1000):
        self._pending = collections.OrderedDict()
        self._max_size = max_size

    def add(self, state):
        if state in self._pending:
            self._pending.move_to_end(state)
        self._pending[state] = True
        if len(self._pending) > self._max_size:
            self._pending.popitem(last=False)
        return state

    def validate_and_consume(self, state):
        if state in self._pending:
            del self._pending[state]
            return True
        return False

_manager = _StateManager()

def start(state):
    return _manager.add(state)

def callback(state, code):
    if _manager.validate_and_consume(state):
        return {"state": state, "code": code}
    raise ValueError("Invalid state")