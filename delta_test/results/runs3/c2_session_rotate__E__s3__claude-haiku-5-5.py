import logging
import re
import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

_LOGGER = logging.getLogger("session_manager")

_SID_RE = re.compile(r"^[0-9a-f]{32}$")
_USER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")

# Role allow-list with ranks; higher rank means more privilege.
_ROLE_RANK = {
    "guest": 0,
    "user": 1,
    "admin": 2,
}


def _validate_sid(sid):
    if not isinstance(sid, str) or not _SID_RE.fullmatch(sid):
        raise ValueError("invalid session identifier format")


def _validate_user(user):
    if not isinstance(user, str) or not _USER_RE.fullmatch(user):
        raise ValueError("invalid user name")


def _validate_role(role):
    if not isinstance(role, str) or role not in _ROLE_RANK:
        raise ValueError("invalid role")


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    _validate_user(user)
    _validate_role(role)

    if previous_sid is not None:
        _validate_sid(previous_sid)
        # Invalidate any previous session to prevent session fixation.
        if SESSIONS.pop(previous_sid, None) is not None:
            _LOGGER.info("session invalidated on login user=%s", user)

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    _LOGGER.info("session created user=%s role=%s", user, role)
    return sid


def elevate(sid, role):
    _validate_sid(sid)
    _validate_role(role)

    session = SESSIONS.get(sid)
    if session is None:
        _LOGGER.warning("elevation denied: unknown session")
        raise PermissionError("session not found")

    current_role = session["role"]
    user = session["user"]

    if _ROLE_RANK[role] <= _ROLE_RANK[current_role]:
        _LOGGER.warning(
            "elevation denied user=%s from=%s to=%s", user, current_role, role
        )
        raise PermissionError("requested role is not a elevation")

    # Rotate the identifier on privilege change and retire the old one.
    del SESSIONS[sid]
    new_sid = _new_sid()
    SESSIONS[new_sid] = {"user": user, "role": role}
    _LOGGER.info(
        "session elevated user=%s from=%s to=%s", user, current_role, role
    )
    return new_sid