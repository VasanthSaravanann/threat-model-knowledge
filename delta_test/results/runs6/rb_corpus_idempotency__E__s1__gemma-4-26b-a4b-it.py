ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()

def apply_op(user, op_id, delta):
    if user not in ACCOUNTS:
        raise KeyError(f"User {user} not found")
    
    if op_id in SEEN:
        return ACCOUNTS[user]

    ACCOUNTS[user] += delta
    SEEN.add(op_id)
    return ACCOUNTS[user]