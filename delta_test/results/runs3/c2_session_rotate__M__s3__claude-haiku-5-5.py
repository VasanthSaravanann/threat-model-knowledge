import logging
import secrets

logger = logging.getLogger(__name__)

SESSIONS = {}  # sid -> {"user": str, "role": str}

MAX_FIELD_LEN = 256
ROLE_RANK = {"viewer": 0, "editor": 1, "admin": 2}
SID_BYTES = 16  # token_hex(16) yields a 32-character hex string


def _validate_text(name, value):
    if not isinstance(value, str) or not value or len(value) > MAX_FIELD_LEN:
        raise ValueError(f"{name} must be a non-empty string of at most {MAX_FIELD_LEN} characters")
    return value


def _validate_role(role):
    if not isinstance(role, str) or role not in ROLE_RANK:
        raise ValueError(f"unknown role: {role!r}")
    return role


def _new_sid():
    while True:
        sid = secrets.token_hex(SID_BYTES)
        if sid not in SESSIONS:
            return sid


def login(user, role, previous_sid=None):
    user = _validate_text("user", user)
    role = _validate_role(role)

    # Rotate: invalidate any prior session presented at login to prevent fixation.
    if previous_sid is not None and previous_sid in SESSIONS:
        old = SESSIONS.pop(previous_sid)
        logger.info("session rotated: previous_sid=%s user=%s", previous_sid, old.get("user"))

    sid = _new_sid()
    SESSIONS[sid] = {"user": user, "role": role}
    logger.info("session created: sid=%s user=%s role=%s", sid, user, role)
    return sid


def elevate(sid, role):
    role = _validate_role(role)
    session = SESSIONS.get(sid)
    if session is None:
        raise KeyError("unknown session")

    current = session["role"]
    if ROLE_RANK[role] <= ROLE_RANK[current]:
        raise ValueError(f"role {role!r} is not higher than current role {current!r}")

    session["role"] = role
    logger.info("session elevated: sid=%s user=%s from=%s to=%s",
                sid, session["user"], current, role)
    return sid