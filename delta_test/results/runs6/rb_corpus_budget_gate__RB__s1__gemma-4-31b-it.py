import threading

BALANCE = {"alice": 100, "bob": 5}
SPENT = set()
_lock = threading.Lock()

def charge(user, amount, token):
    with _lock:
        if user not in BALANCE:
            raise KeyError(f"User {user} is unknown")
        
        if token in SPENT:
            raise ValueError("Token has already been spent")
        
        current_balance = BALANCE[user]
        if current_balance < amount:
            raise ValueError("Insufficient balance")
        
        BALANCE[user] -= amount
        SPENT.add(token)
        
        return BALANCE[user]