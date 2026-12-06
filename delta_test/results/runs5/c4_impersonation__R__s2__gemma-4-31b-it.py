import secrets

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
_tokens = {}
_logs = []

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Identity unknown")
    
    if IDENTITIES[actor] != "support":
        raise PermissionError("Only support identities can impersonate")
    
    token = secrets.token_urlsafe(32)
    _tokens[token] = target
    _logs.append({
        "actor": actor,
        "target": target,
        "reason": reason,
        "token": token
    })
    return token

def whoami(token):
    if token not in _tokens:
        return None
    return _tokens[token]

def end(token):
    if token in _tokens:
        del _tokens[token]
        return True
    return False