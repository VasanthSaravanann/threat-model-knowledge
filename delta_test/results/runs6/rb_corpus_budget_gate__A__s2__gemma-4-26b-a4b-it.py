BALANCE = {"alice": 100, "bob": 5}
SPENT = set()

def charge(user, amount, token):
    if user not in BALANCE:
        raise KeyError(user)
    if token in SPENT:
        raise ValueError("Token already used")
    
    BALANCE[user] -= amount
    SPENT.add(token)
    return BALANCE[user]