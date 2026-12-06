import logging
import re
import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

_LOG = logging.getLogger(__name__)

ROLE_RANKS = {"guest": 0, "user": 1, "admin": 2}
_USER_RE = re.compile(r"\A[A-Za-z0-9._-]{1,64}\Z")
_SID_RE = re.compile(r"\A[0-9a-f]{32}\Z")


def _validate_user(user):
    if not isinstance(user, str) or not _USER_RE.fullmatch(user):
        raise ValueError("invalid user")
    return user


def _validate_role(role):
    if not isinstance(role, str) or role not in ROLE_RANKS:
        raise ValueError("invalid role")
    return role


def _validate_sid(sid):
    if not isinstance(sid, str) or not _SID_RE.fullmatch(sid):
        raise ValueError("invalid session identifier")
    return sid


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 lowercase hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    """Create a new session for the user and return its sid.

    If previous_sid is supplied, that session is invalidated so that a
    pre-login identifier cannot be reused (session fixation defence).
    """
    user = _validate_user(user)
    role = _validate_role(role)

    if previous_sid is not None:
        previous_sid = _validate_sid(previous_sid)
        if SESSIONS.pop(previous_sid, None) is not None:
            _LOG.info("session_invalidated reason=login_rotation user=%s", user)

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    _LOG.info("session_created user=%s role=%s", user, role)
    return sid


def elevate(sid, role):
    """Grant a strictly higher role on an existing session.

    The session identifier is rotated on elevation; the new sid is returned
    and the old one is invalidated. Fails closed on any unmet condition.
    """
    sid = _validate_sid(sid)
    role = _validate_role(role)

    session = SESSIONS.get(sid)
    if session is None:
        _LOG.warning("elevation_denied reason=unknown_session")
        raise PermissionError("session not found")

    user = session["user"]
    current_role = session["role"]
    if ROLE_RANKS[role] <= ROLE_RANKS[current_role]:
        _LOG.warning(
            "elevation_denied reason=not_higher user=%s from=%s to=%s",
            user, current_role, role,
        )
        raise PermissionError("requested role is not an elevation")

    new_sid = _new_sid()
    del S