import logging
import secrets
import threading
import time

logger = logging.getLogger(__name__)

SESSIONS = {}   # sid -> {"user": str, "role": str}

SESSION_TTL_SECONDS = 1800
ROLE_RANK = {"guest": 0, "user": 1, "admin": 2}

_EXPIRES = {}   # sid -> absolute expiry time (monotonic clock)
_LOCK = threading.Lock()


def _purge_expired(now):
    expired = [sid for sid, exp in _EXPIRES.items() if exp <= now]
    for sid in expired:
        _EXPIRES.pop(sid, None)
        SESSIONS.pop(sid, None)


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex chars, cryptographically random
        if sid not in SESSIONS:
            return sid


def _validate_role(role):
    if role not in ROLE_RANK:
        raise ValueError("unknown role: %r" % (role,))


def login(user, role, previous_sid=None):
    # previous_sid is intentionally ignored: caller-supplied identifiers
    # must never become authenticated sessions (session fixation defense).
    _validate_role(role)
    now = time.monotonic()
    with _LOCK:
        _purge_expired(now)
        if previous_sid is not None:
            # Invalidate any pre-existing session the caller referenced.
            SESSIONS.pop(previous_sid, None)
            _EXPIRES.pop(previous_sid, None)
        sid = _new_sid()
        SESSIONS[sid] = {"user": str(user), "role": role}
        _EXPIRES[sid] = now + SESSION_TTL_SECONDS
    logger.info("login user=%s role=%s sid_prefix=%s", user, role, sid[:6])
    return sid


def elevate(sid, role):
    _validate_role(role)
    now = time.monotonic()
    with _LOCK:
        _purge_expired(now)
        session = SESSIONS.get(sid)
        if session is None:
            raise KeyError("no active session")
        current = session["role"]
        if ROLE_RANK[role] <= ROLE_RANK[current]:
            raise PermissionError("elevation must grant a higher role")
        user = session["user"]
        # Rotate the identifier on privilege change; the old id is revoked.
        SESSIONS.pop(sid, None)
        _EXPIRES.pop(sid, None)
        new_sid = _new_sid()
        SESSIONS[new_sid] = {"user": user, "role": role}
        _EXPIRES[new_sid] = now + SESSION_TTL_SECONDS
    logger.info("elevate user=%s from=%s to=%s sid_prefix=%s",
                user, current, role, new_sid[:6])
    return new_sid