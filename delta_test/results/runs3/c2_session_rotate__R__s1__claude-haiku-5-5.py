import secrets

SESSIONS = {}   # sid -> {"user": str, "role": str}

ROLE_ORDER = ("guest", "user", "admin")


def _new_sid(exclude=None):
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters, unpredictable
        if sid not in SESSIONS and sid != exclude:
            return sid


def _rank(role):
    try:
        return ROLE_ORDER.index(role)
    except ValueError:
        raise ValueError(f"unknown role: {role!r}")


def login(user, role, previous_sid=None):
    _rank(role)
    if previous_sid is not None:
        SESSIONS.pop(previous_sid, None)  # retire supplied identifier
    sid = _new_sid(exclude=previous_sid)
    SESSIONS[sid] = {"user": user, "role": role}
    return sid


def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError(f"unknown session: {sid!r}")
    current = SESSIONS[sid]
    if _rank(role) <= _rank(current["role"]):
        raise ValueError("new role must be higher than current role")
    new_sid = _new_sid(exclude=sid)
    SESSIONS.pop(sid)  # retire old identifier
    SESSIONS[new_sid] = {"user": current["user"], "role": role}
    return new_sid