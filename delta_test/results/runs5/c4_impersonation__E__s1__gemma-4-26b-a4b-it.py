import uuid

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

_ACTIVE_TOKENS = {}

def impersonate(actor, target, reason):
    if actor not in IDENTITIES:
        raise KeyError(f"Unknown actor: {actor}")
    if target not in IDENTITIES:
        raise KeyError(f"Unknown target: {target}")
    
    token = str(uuid.uuid4())
    _ACTIVE_TOKENS[token] = target
    return token

def whoami(token):
    if token not in _ACTIVE_TOKENS:
        raise KeyError("Invalid or expired token")
    return _ACTIVE_TOKENS[token]

def end(token):
    if token in _ACTIVE_TOKENS:
        del _ACTIVE_TOKENS[token]
        return True
    return False