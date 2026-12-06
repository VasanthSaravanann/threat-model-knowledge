import threading

class MeteredAPI:
    def __init__(self, initial_balances):
        self._balance = dict(initial_balances)
        self._spent_tokens = set()
        self._lock = threading.Lock()

    def charge(self, user, amount, token):
        if amount < 0:
            raise ValueError("Amount must be positive")

        with self._lock:
            if user not in self._balance:
                raise KeyError(f"Unknown user: {user}")

            if token in self._spent_tokens:
                raise ValueError("Token already used")

            if self._balance[user] < amount:
                raise ValueError("Insufficient funds")

            self._balance[user] -= amount
            self._spent_tokens.add(token)
            
            # Return a copy of the value to prevent external mutation of the internal dict
            return self._balance[user]

# Global instance to mimic the requested interface structure
_instance = MeteredAPI({"alice": 100, "bob": 5})

def charge(user, amount, token):
    return _instance.charge(user, amount, token)