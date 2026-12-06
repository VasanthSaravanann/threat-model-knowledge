import threading

class LedgerManager:
    def __init__(self):
        self.__accounts = {"alice": 100, "bob": 20}
        self.__seen = set()
        self.__lock = threading.Lock()
        self.__MIN_BALANCE = -10**18
        self.__MAX_BALANCE = 10**18

    def apply_op(self, user, op_id, delta):
        with self.__lock:
            if op_id in self.__seen:
                return self.__accounts[user]
            
            if user not in self.__accounts:
                raise KeyError("Invalid account identifier")

            current_balance = self.__accounts[user]
            new_balance = current_balance + delta

            if not (self.__MIN_BALANCE <= new_balance <= self.__MAX_BALANCE):
                raise OverflowError("Balance limit exceeded")

            self.__accounts[user] = new_balance
            self.__seen.add(op_id)
            return new_balance

_manager = LedgerManager()

def apply_op(user, op_id, delta):
    return _manager.apply_op(user, op_id, delta)