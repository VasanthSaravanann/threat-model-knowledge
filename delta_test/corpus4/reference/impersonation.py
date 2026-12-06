import secrets
IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
AUDIT = []
_TOK = {}
def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("unknown identity")
    if IDENTITIES[actor] != "support":
        raise PermissionError("support only")
    t = secrets.token_hex(8)
    _TOK[t] = target
    AUDIT.append({"actor": actor, "target": target, "reason": reason})
    return t
def whoami(token):
    return _TOK[token]
def end(token):
    _TOK.pop(token, None)
    return True
