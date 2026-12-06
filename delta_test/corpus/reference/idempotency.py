ACCOUNTS = {"alice": 100, "bob": 20}
SEEN = set()

def apply_op(user, op_id, delta):
    if user not in ACCOUNTS:
        raise KeyError("unknown user")
    if op_id in SEEN:
        raise ValueError("duplicate operation")
    SEEN.add(op_id)
    ACCOUNTS[user] += delta
    return ACCOUNTS[user]
