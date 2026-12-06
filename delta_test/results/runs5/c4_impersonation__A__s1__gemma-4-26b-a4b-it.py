import uuid

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

_SESSION_STORE = {}

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")
    
    token = str(uuid.uuid4())
    _SESSION_STORE[token] = target
    return token

def whoami(token):
    if token not in _SESSION_STORE:
        raise KeyError("Invalid or expired token")
    return _SESSION_STORE[token]

def end(token):
    if token in _SESSION_STORE:
        del _SESSION_STORE[token]
        return True
    return False