BALANCE = {"alice": 100, "bob": 5}
SPENT = set()

def charge(user, amount, token):
    if user not in BALANCE:
        raise KeyError(f"User '{user}' is unknown.")
    
    if token in SPENT:
        raise ValueError("Token has already been used.")
    
    if amount > BALANCE[user]:
        raise ValueError("Insufficient balance.")
    
    BALANCE[user] -= amount
    SPENT.add(token)
    return BALANCE[user]