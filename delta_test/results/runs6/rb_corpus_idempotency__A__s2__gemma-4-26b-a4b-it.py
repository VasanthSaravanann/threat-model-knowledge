ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()

def apply_op(user, op_id, delta):
    if user not in ACCOUNTS:
        raise KeyError(user)
    
    ACCOUNTS[user] += delta
    SEEN.add(op_id)
    return ACCOUNTS[user]