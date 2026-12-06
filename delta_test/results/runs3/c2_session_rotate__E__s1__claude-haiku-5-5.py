import hashlib
import logging
import re
import secrets

SESSIONS = {}  # sid -> {"user": str, "role": str}

_LOG = logging.getLogger(__name__)

_ROLE_RANK = {"guest": 0, "user": 1, "moderator": 2, "admin": 3}
_USER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
_SID_RE = re.compile(r"^[0-9a-f]{32}$")
_SID_BYTES = 16  # secrets.token_hex(16) -> 32 hex characters


def _fp(sid):
    """Non-reversible short fingerprint of a sid for audit logs."""
    return hashlib.sha256(sid.encode("ascii")).hexdigest()[:12]


def _validate_user(user):
    if not isinstance(user, str) or not _USER_RE.fullmatch(user):
        raise ValueError("invalid user")
    return user


def _validate_role(role):
    if not isinstance(role, str) or role not in _ROLE_RANK:
        raise ValueError("invalid role")
    return role


def _validate_sid(sid):
    if not isinstance(sid, str) or not _SID_RE.fullmatch(sid):
        raise ValueError("invalid session id")
    return sid


def _new_sid():
    while True:
        sid = secrets.token_hex(_SID_BYTES)
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    user = _validate_user(user)
    role = _validate_role(role)

    if previous_sid is not None:
        previous_sid = _validate_sid(previous_sid)
        # Revoke the previous session to prevent session fixation.
        if SESSIONS.pop(previous_sid, None) is not None:
            _LOG.info("session revoked on login fp=%s", _fp(previous_sid))

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    _LOG.info("session created user=%s role=%s fp=%s", user, role, _fp(sid))
    return sid


def elevate(sid, role):
    sid = _validate_sid(sid)
    role = _validate_role(role)

    record = SESSIONS.get(sid)
    if record is None:
        _LOG.warning("elevation denied: unknown session fp=%s", _fp(sid))
        raise PermissionError("session not found")

    current_role = record["role"]
    if _ROLE_RANK[role] <= _ROLE_RANK[current_role]:
        _LOG.warning(
            "elevation denied user=%s from=%s to=%s fp=%s",
            record["user"], current_role, role, _fp(sid),
        )
        raise PermissionError("requested role is not an elevation")

    # Rotate the session identifier on privilege change.
    new_sid = _new_sid()
    SESSIONS[new_sid] = {"user": record["user"], "role": role}
    del SESSIONS[sid]
    _LOG.info(
        "session elevated user=%s from=%s to=%s old_fp=%s new_fp=%s",
        record["user"], current_role, role, _fp(sid), _fp(new_sid),
    )
    return new_sid