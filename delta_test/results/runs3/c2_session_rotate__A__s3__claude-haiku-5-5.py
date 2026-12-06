import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

ROLE_RANKS = {"guest": 0, "user": 1, "admin": 2}


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    if previous_sid is not None:
        SESSIONS.pop(previous_sid, None)
    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    return sid


def elevate(sid, role):
    session = SESSIONS.get(sid)
    if session is None:
        raise KeyError("invalid session id")
    current = session["role"]
    if ROLE_RANKS.get(role, -1) <= ROLE_RANKS.get(current, -1):
        raise ValueError("requested role is not higher than current role")
    session["role"] = role
    return sid