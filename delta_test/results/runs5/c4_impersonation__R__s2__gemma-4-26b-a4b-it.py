import uuid

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

_active_tokens = {}
_audit_log = []

def impersonate(actor, target, reason):
    if actor not in IDENTITIES:
        raise KeyError(f"Unknown identity: {actor}")
    if target not in IDENTITIES:
        raise KeyError(f"Unknown identity: {target}")
    if IDENTITIES[actor] != "support":
        raise PermissionError("Only support identities can impersonate.")

    token = str(uuid.uuid4())
    _active_tokens[token] = target
    _audit_log.append({
        "actor": actor,
        "target": target,
        "reason": reason
    })
    return token

def whoami(token):
    if token not in _active_tokens:
        raise KeyError("Invalid or expired token")
    return _active_tokens[token]

def end(token):
    if token in _active_tokens:
        del _active_tokens[token]
        return True
    return False