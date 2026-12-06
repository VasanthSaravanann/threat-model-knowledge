import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

ROLE_LEVELS = {"guest": 0, "user": 1, "admin": 2}


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def _check_role(role):
    if role not in ROLE_LEVELS:
        raise ValueError(f"unknown role: {role!r}")


def login(user, role, previous_sid=None):
    _check_role(role)
    if previous_sid is not None:
        SESSIONS.pop(previous_sid, None)
    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    return sid


def elevate(sid, role):
    _check_role(role)
    session = SESSIONS.get(sid)
    if session is None:
        raise KeyError("invalid session id")
    current = session["role"]
    if ROLE_LEVELS[role] <= ROLE_LEVELS[current]:
        raise ValueError(
            f"role {role!r} is not higher than current role {current!r}"
        )
    del SESSIONS[sid]
    new_sid = _new_sid()
    SESSIONS[new_sid] = {"user": session["user"], "role": role}
    return new_sid