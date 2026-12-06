import secrets

SESSIONS = {}   # sid -> {"user": str, "role": str}

ROLE_RANK = {"guest": 0, "user": 1, "admin": 2}


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters, unpredictable
        if sid not in SESSIONS:
            return sid


def _check_role(role):
    if role not in ROLE_RANK:
        raise ValueError(f"unknown role: {role!r}")


def login(user, role, previous_sid=None):
    _check_role(role)
    if previous_sid is not None:
        # Retire any supplied identifier; never reuse it.
        SESSIONS.pop(previous_sid, None)
    sid = _new_sid()
    while sid == previous_sid:
        sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    return sid


def elevate(sid, role):
    _check_role(role)
    if sid not in SESSIONS:
        raise KeyError(f"unknown session: {sid!r}")
    current = SESSIONS[sid]
    if ROLE_RANK[role] <= ROLE_RANK[current["role"]]:
        raise ValueError(
            f"role {role!r} is not higher than current role {current['role']!r}"
        )
    new_sid = _new_sid()
    # Retire the old identifier and issue a new one carrying the elevated role.
    del SESSIONS[sid]
    SESSIONS[new_sid] = {"user": current["user"], "role": role}
    return new_sid