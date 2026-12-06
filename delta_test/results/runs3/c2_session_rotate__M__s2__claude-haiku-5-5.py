import hashlib
import logging
import re
import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

_LOG = logging.getLogger(__name__)

MAX_USER_LENGTH = 128
ROLE_RANK = {"guest": 0, "user": 1, "admin": 2}
_SID_RE = re.compile(r"[0-9a-f]{32}")


def _validate_user(user):
    if not isinstance(user, str):
        raise TypeError("user must be a str")
    if not user or len(user) > MAX_USER_LENGTH:
        raise ValueError("user must be 1..%d characters" % MAX_USER_LENGTH)
    return user


def _validate_role(role):
    if not isinstance(role, str):
        raise TypeError("role must be a str")
    if role not in ROLE_RANK:
        raise ValueError("unknown role: %r" % (role,))
    return role


def _validate_sid(sid):
    if not isinstance(sid, str) or not _SID_RE.fullmatch(sid):
        raise ValueError("malformed session id")
    return sid


def _log_ref(sid):
    # Never log raw session identifiers; log a non-reversible reference.
    return hashlib.sha256(sid.encode("ascii")).hexdigest()[:12]


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex characters
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    user = _validate_user(user)
    role = _validate_role(role)

    if previous_sid is not None:
        previous_sid = _validate_sid(previous_sid)
        # Invalidate any prior session to prevent session fixation.
        if SESSIONS.pop(previous_sid, None) is not None:
            _LOG.info("session rotated: previous=%s", _log_ref(previous_sid))

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    _LOG.info("session created: ref=%s user=%r role=%s", _log_ref(sid), user, role)
    return sid


def elevate(sid, role):
    sid = _validate_sid(sid)
    role = _validate_role(role)

    session = SESSIONS.get(sid)
    if session is None:
        raise KeyError("no such session")

    current = session["role"]
    if ROLE_RANK[role] <= ROLE_RANK[current]:
        _LOG.warning(
            "elevation refused: ref=%s user=%r from=%s to=%s",
            _log_ref(sid), session["user"], current, role,
        )
        raise PermissionError("requested role is not higher than current role")

    session["role"] = role
    _LOG.info(
        "session elevated: ref=%s user=%r from=%s to=%s",
        _log_ref(sid), session["user"], current, role,
    )
    return sid