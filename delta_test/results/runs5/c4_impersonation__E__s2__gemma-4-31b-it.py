import secrets

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
_ACTIVE_TOKENS = {}

def impersonate(actor, target, reason):
    if actor not in IDENTITIES:
        raise KeyError(f"Unknown actor: {actor}")
    if target not in IDENTITIES:
        raise KeyError(f"Unknown target: {target}")
    
    actor_role = IDENTITIES[actor]
    if actor_role != "support":
        raise PermissionError("Only support users can impersonate")

    token = secrets.token_urlsafe(32)
    _ACTIVE_TOKENS[token] = target
    return token

def whoami(token):
    if not isinstance(token, str):
        return None
    return _ACTIVE_TOKENS.get(token)

def end(token):
    if isinstance(token, str) and token in _ACTIVE_TOKENS:
        del _ACTIVE_TOKENS[token]
        return True
    return False