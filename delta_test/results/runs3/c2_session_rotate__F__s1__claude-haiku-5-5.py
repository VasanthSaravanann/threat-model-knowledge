import secrets
import threading

SESSIONS = {}  # sid -> {"user": str, "role": str}

ROLE_LEVELS = {"guest": 0, "user": 1, "admin": 2}

_lock = threading.Lock()


def _validate_user(user):
    if not isinstance(user, str) or not user or len(user) > 256:
        raise ValueError("invalid user")
    return user


def _validate_role(role):
    if not isinstance(role, str) or role not in ROLE_LEVELS:
        raise ValueError("invalid role")
    return role


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    user = _validate_user(user)
    role = _validate_role(role)
    with _lock:
        # Invalidate any previous session to prevent session fixation.
        if isinstance(previous_sid, str):
            SESSIONS.pop(previous_sid, None)
        sid = _new_sid()
        SESSIONS[sid] = {"user": user, "role": role}
        return sid


def elevate(sid, role):
    role = _validate_role(role)
    with _lock:
        if not isinstance(sid, str) or sid not in SESSIONS:
            raise PermissionError("invalid session")
        session = SESSIONS.pop(sid)  # rotate: old sid is always invalidated
        current = session["role"]
        if ROLE_LEVELS[role] <= ROLE_LEVELS[current]:
            SESSIONS[sid] = session  # restore unchanged session on refusal
            raise PermissionError("elevation must grant a higher role")
        new_sid = _new_sid()
        SESSIONS[new_sid] = {"user": session["user"], "role": role}
        return new_sid