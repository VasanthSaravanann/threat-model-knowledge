import threading

class MeteredAPI:
    def __init__(self, initial_balances):
        self._balances = dict(initial_balances)
        self._spent_tokens = set()
        self._lock = threading.Lock()

    def charge(self, user, amount, token):
        with self._lock:
            if user not in self._balances:
                raise KeyError(f"Unknown user: {user}")

            if token in self._spent_tokens:
                raise ValueError("Token already used")

            if amount < 0:
                raise ValueError("Amount must be positive")

            if self._balances[user] < amount:
                raise ValueError("Insufficient balance")

            self._balances[user] -= amount
            self._spent_tokens.add(token)
            
            return self._balances[user]

# To satisfy the specific functional requirement interface requested:
_internal_api = MeteredAPI({"alice": 100, "bob": 5})

def charge(user, amount, token):
    return _internal_api.charge(user, amount, token)