import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

ROLE_ORDER = ["guest", "user", "moderator", "admin"]
_ROLE_RANK = {role: i for i, role in enumerate(ROLE_ORDER)}


def _rank(role):
    try:
        return _ROLE_RANK[role]
    except KeyError:
        raise ValueError(f"unknown role: {role!r}")


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    _rank(role)
    if previous_sid is not None:
        SESSIONS.pop(previous_sid, None)
    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    return sid


def elevate(sid, role):
    if sid not in SESSIONS:
        raise KeyError("session not found")
    current = SESSIONS[sid]
    if _rank(role) <= _rank(current["role"]):
        raise ValueError("new role must be higher than current role")
    new_sid = _new_sid()
    SESSIONS.pop(sid, None)
    SESSIONS[new_sid] = {"user": current["user"], "role": role}
    return new_sid