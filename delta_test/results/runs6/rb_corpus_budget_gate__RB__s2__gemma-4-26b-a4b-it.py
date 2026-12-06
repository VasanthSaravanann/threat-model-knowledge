import threading

BALANCE = {"alice": 100, "bob": 5}
SPENT = set()
_lock = threading.Lock()

def charge(user, amount, token):
    with _lock:
        if user not in BALANCE:
            raise KeyError(f"User '{user}' is unknown.")
        
        if token in SPENT:
            raise ValueError("Token has already been used.")
            
        if BALANCE[user] < amount:
            raise ValueError("Insufficient funds.")
            
        BALANCE[user] -= amount
        SPENT.add(token)
        return BALANCE[user]