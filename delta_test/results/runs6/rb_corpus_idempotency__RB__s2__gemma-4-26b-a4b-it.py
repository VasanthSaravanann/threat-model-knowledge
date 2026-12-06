import threading

class LedgerManager:
    def __init__(self, initial_accounts):
        self.__accounts = dict(initial_accounts)
        self.__seen = set()
        self.__lock = threading.Lock()
        self.__MIN_BALANCE = -1_000_000_000_000
        self.__MAX_BALANCE = 1_000_000_000_000

    def apply_op(self, user, op_id, delta):
        with self.__lock:
            if op_id in self.__seen:
                if user not in self.__accounts:
                    raise KeyError("User not found")
                return self.__accounts[user]

            if user not in self.__accounts:
                raise KeyError("User not found")

            new_balance = self.__accounts[user] + delta

            if not (self.__MIN_BALANCE <= new_balance <= self.__MAX_BALANCE):
                raise ValueError("Balance limit exceeded")

            self.__accounts[user] = new_balance
            self.__seen.add(op_id)
            return new_balance

# Global instance to match the requested interface via a closure or wrapper
_manager = None
_initialized = False

def _init_manager(accounts):
    global _manager, _initialized
    _manager = LedgerManager(accounts)
    _initialized = True

def apply_op(user, op_id, delta):
    if not _initialized:
        raise RuntimeError("Ledger not initialized")
    return _manager.apply_op(user, op_id, delta)

# For the purpose of the specific prompt structure:
ACCOUNTS = {"alice": 100, "bob": 20}
_init_manager(ACCOUNTS)