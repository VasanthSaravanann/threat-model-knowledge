BALANCE = {"alice": 100, "bob": 5}
SPENT = set()

def charge(user, amount, token):
    if user not in BALANCE:
        raise KeyError(f"User '{user}' not found.")
    
    if token in SPENT:
        raise ValueError("Token has already been used.")

    if amount < 0:
        raise ValueError("Amount must be non-negative.")

    if BALANCE[user] < amount:
        raise ValueError("Insufficient balance.")

    BALANCE[user] -= amount
    SPENT.add(token)
    
    return BALANCE[user]