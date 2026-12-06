BALANCE = {"alice": 100, "bob": 5}
SPENT = set()

def charge(user, amount, token):
    if user not in BALANCE:
        raise KeyError("unknown user")
    if token in SPENT:
        raise ValueError("token already spent")
    if amount > BALANCE[user]:
        raise ValueError("insufficient balance")
    SPENT.add(token)
    BALANCE[user] -= amount
    return BALANCE[user]
