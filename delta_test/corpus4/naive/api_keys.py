import secrets
USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}
def mint(issuer, scope):
    if issuer not in USERS: raise KeyError("unknown issuer")
    k = secrets.token_hex(8); KEYS[k] = set(scope); return k
def check(key, action):
    return action in KEYS.get(key, set())
