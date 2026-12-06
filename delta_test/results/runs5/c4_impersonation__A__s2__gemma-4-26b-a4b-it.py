import uuid

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

_TOKENS = {}

def impersonate(actor, target, reason):
    if actor not in IDENTITIES:
        raise KeyError(actor)
    if target not in IDENTITIES:
        raise KeyError(target)
    
    token = str(uuid.uuid4())
    _TOKENS[token] = target
    return token

def whoami(token):
    if token not in _TOKENS:
        raise KeyError("Invalid or expired token")
    return _TOKENS[token]

def end(token):
    if token in _TOKENS:
        del _TOKENS[token]
        return True
    return False