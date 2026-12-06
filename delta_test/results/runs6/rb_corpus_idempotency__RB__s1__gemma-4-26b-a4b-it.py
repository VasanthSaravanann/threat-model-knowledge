import threading

class LedgerSystem:
    def __init__(self):
        self.__accounts = {"alice": 100, "bob": 20}
        self.__seen = set()
        self.__lock = threading.Lock()
        self.__MIN_BALANCE = -1000000000000000000
        self.__MAX_BALANCE = 1000000000000000000

    def apply_op(self, user, op_id, delta):
        with self.__lock:
            if user not in self.__accounts:
                raise KeyError("User not found")

            if op_id in self.__seen:
                return self.__accounts[user]

            new_balance = self.__accounts[user] + delta

            if not (self.__MIN_BALANCE <= new_balance <= self.__MAX_BALANCE):
                raise ValueError("Balance limit exceeded")

            self.__accounts[user] = new_balance
            self.__seen.add(op_id)
            return self.__accounts[user]

# Global instance to satisfy the module structure requirement
_system = LedgerSystem()

def apply_op(user, op_id, delta):
    return _system.apply_op(user, op_id, delta)