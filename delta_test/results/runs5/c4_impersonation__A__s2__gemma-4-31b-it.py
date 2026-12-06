import secrets

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
_active_tokens = {}

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Identity unknown")
    
    token = secrets.token_urlsafe(32)
    _active_tokens[token] = target
    return token

def whoami(token):
    if token not in _active_tokens:
        return None
    return _active_tokens[token]

def end(token):
    if token in _active_tokens:
        del _active_tokens[token]
        return True
    return False