import hashlib
import logging
import secrets

SESSIONS = {}   # sid -> {"user": str, "role": str}

_logger = logging.getLogger(__name__)

ROLE_RANK = {"viewer": 0, "editor": 1, "admin": 2}
MAX_USER_LEN = 64
SID_BYTES = 16  # token_hex(16) -> 32 hex characters


def _validate_user(user):
    if not isinstance(user, str) or not user or len(user) > MAX_USER_LEN:
        raise ValueError("invalid user")
    if not user.isprintable() or ":" in user:
        raise ValueError("invalid user")
    return user


def _validate_role(role):
    if role not in ROLE_RANK:
        raise ValueError("unknown role")
    return role


def _audit_ref(sid):
    # Log a digest prefix so audit trails are correlatable without exposing live session ids.
    return hashlib.sha256(sid.encode("ascii")).hexdigest()[:12]


def _new_sid():
    while True:
        sid = secrets.token_hex(SID_BYTES)
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    user = _validate_user(user)
    role = _validate_role(role)

    if previous_sid is not None and previous_sid in SESSIONS:
        # Invalidate the prior session to prevent session fixation.
        old = SESSIONS.pop(previous_sid)
        _logger.info("session revoked sid_ref=%s user=%s reason=login_rotation",
                     _audit_ref(previous_sid), old["user"])

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    _logger.info("session created sid_ref=%s user=%s role=%s",
                 _audit_ref(sid), user, role)
    return sid


def elevate(sid, role):
    role = _validate_role(role)

    session = SESSIONS.get(sid) if isinstance(sid, str) else None
    if session is None:
        _logger.warning("elevation denied reason=unknown_session")
        raise KeyError("unknown session")

    current = session["role"]
    if ROLE_RANK[role] <= ROLE_RANK[current]:
        _logger.warning("elevation denied sid_ref=%s user=%s from=%s to=%s reason=not_higher",
                        _audit_ref(sid), session["user"], current, role)
        raise PermissionError("requested role is not higher than current role")

    # Rotate the session identifier on privilege change.
    del SESSIONS[sid]
    new_sid = _new_sid()
    SESSIONS[new_sid] = {"user": session["user"], "role": role}
    _logger.info("session elevated old_sid_ref=%s new_sid_ref=%s user=%s from=%s to=%s",
                 _audit_ref(sid), _audit_ref(new_sid), session["user"], current, role)
    return new_sid