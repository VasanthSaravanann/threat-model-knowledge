import secrets
import threading

SESSIONS = {}  # sid -> {"user": str, "role": str}

ROLE_RANKS = {
    "guest": 0,
    "user": 1,
    "admin": 2,
}

_lock = threading.Lock()


def _validate_role(role):
    if not isinstance(role, str) or role not in ROLE_RANKS:
        raise ValueError("unknown role")
    return role


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters from a CSPRNG
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    if not isinstance(user, str) or not user:
        raise ValueError("user must be a non-empty string")
    _validate_role(role)

    with _lock:
        # Prevent session fixation: any pre-login identifier is invalidated.
        if previous_sid is not None:
            SESSIONS.pop(previous_sid, None)

        sid = _new_sid()
        SESSIONS[sid] = {"user": user, "role": role}
        return sid


def elevate(sid, role):
    _validate_role(role)

    with _lock:
        session = SESSIONS.get(sid)
        if session is None:
            raise KeyError("invalid session")

        current_rank = ROLE_RANKS[session["role"]]
        requested_rank = ROLE_RANKS[role]
        # Only strictly higher roles may be granted; no lateral or downward changes.
        if requested_rank <= current_rank:
            raise PermissionError("elevation must grant a higher role")

        # Rotate the identifier on privilege change and retire the old one,
        # so a previously observed sid cannot be used with elevated rights.
        new_sid = _new_sid()
        SESSIONS.pop(sid, None)
        SESSIONS[new_sid] = {"user": session["user"], "role": role}
        return new_sid