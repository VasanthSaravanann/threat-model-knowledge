import secrets
import threading
import time

SESSIONS = {}  # sid -> {"user": str, "role": str, "created": float}

SESSION_TTL_SECONDS = 12 * 60 * 60
SID_BYTES = 16  # secrets.token_hex(16) -> 32 hex characters

ROLE_RANK = {
    "guest": 0,
    "user": 1,
    "editor": 2,
    "admin": 3,
}

_lock = threading.RLock()


def _validate_role(role):
    if not isinstance(role, str) or role not in ROLE_RANK:
        raise ValueError("invalid role")
    return role


def _validate_user(user):
    if not isinstance(user, str) or not user or len(user) > 256:
        raise ValueError("invalid user")
    return user


def _new_sid():
    while True:
        sid = secrets.token_hex(SID_BYTES)
        if sid not in SESSIONS:
            return sid


def _get_live_session(sid):
    if not isinstance(sid, str) or len(sid) != 32:
        raise KeyError("invalid session")
    session = SESSIONS.get(sid)
    if session is None:
        raise KeyError("invalid session")
    if time.time() - session["created"] > SESSION_TTL_SECONDS:
        del SESSIONS[sid]
        raise KeyError("session expired")
    return session


def login(user, role, previous_sid=None):
    """Create a new session for the user and return its sid.

    If previous_sid is supplied, that session is invalidated so that
    a pre-login identifier (possibly planted by an attacker) cannot be
    reused after authentication (session fixation defense).
    """
    _validate_user(user)
    _validate_role(role)
    with _lock:
        if previous_sid is not None:
            SESSIONS.pop(previous_sid, None)
        sid = _new_sid()
        SESSIONS[sid] = {"user": user, "role": role, "created": time.time()}
        return sid


def elevate(sid, role):
    """Grant a strictly higher role on an existing session.

    The old sid is invalidated and a fresh sid is issued and returned,
    so a stolen pre-elevation identifier cannot be used with elevated
    privileges, and the caller must use the returned sid from now on.
    """
    _validate_role(role)
    with _lock:
        session = _get_live_session(sid)
        current_rank = ROLE_RANK[session["role"]]
        requested_rank = ROLE_RANK[role]
        if requested_rank <= current_rank:
            raise PermissionError("role elevation must increase privileges")
        del SESSIONS[sid]
        new_sid = _new_sid()
        SESSIONS[new_sid] = {
            "user": session["user"],
            "role": role,
            "created": time.time(),
        }
        return new_sid