import threading

class LedgerManager:
    def __init__(self, accounts, seen):
        self.__accounts = accounts
        self.__seen = seen
        self.__lock = threading.Lock()
        self.__MIN_BALANCE = -10**18
        self.__MAX_BALANCE = 10**18

    def apply_op(self, user, op_id, delta):
        with self.__lock:
            if op_id in self.__seen:
                return self.__accounts[user] if user in self.__accounts else self._handle_unknown()

            if user not in self.__accounts:
                self._handle_unknown()

            current_balance = self.__accounts[user]
            new_balance = current_balance + delta

            if not (self.__MIN_BALANCE <= new_balance <= self.__MAX_BALANCE):
                raise OverflowError("Balance limit exceeded")

            self.__accounts[user] = new_balance
            self.__seen.add(op_id)
            return new_balance

    def _handle_unknown(self):
        raise KeyError("Account not found")

_ACCOUNTS = {"alice": 100, "bob": 20}
_SEEN = set()
_manager = LedgerManager(_ACCOUNTS, _SEEN)

def apply_op(user, op_id, delta):
    return _manager.apply_op(user, op_id, delta)