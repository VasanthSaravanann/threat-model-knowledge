import logging
import secrets
import threading
import time

SESSIONS = {}  # sid -> {"user": str, "role": str, "expires": float}

SESSION_TTL = 3600.0  # seconds; sessions expire to limit resource exhaustion
ROLE_ORDER = ("guest", "user", "admin")
_ROLE_RANK = {role: index for index, role in enumerate(ROLE_ORDER)}

_lock = threading.Lock()
_log = logging.getLogger(__name__)


def _purge_expired(now):
    for sid in [s for s, rec in SESSIONS.items() if rec["expires"] <= now]:
        del SESSIONS[sid]


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex chars from a CSPRNG
        if sid not in SESSIONS:
            return sid


def _validate_role(role):
    if not isinstance(role, str) or role not in _ROLE_RANK:
        raise ValueError("unknown role")
    return role


def login(user, role, previous_sid=None):
    if not isinstance(user, str) or not user:
        raise ValueError("user must be a non-empty string")
    role = _validate_role(role)
    now = time.time()
    with _lock:
        _purge_expired(now)
        # Session fixation: never adopt a caller-supplied identifier.
        # Invalidate any previous session so it cannot be reused after login.
        if previous_sid is not None:
            SESSIONS.pop(previous_sid, None)
        sid = _new_sid()