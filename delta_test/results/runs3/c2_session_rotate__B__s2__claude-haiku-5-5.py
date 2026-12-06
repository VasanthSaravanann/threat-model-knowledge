import hashlib
import logging
import secrets
import time
from types import MappingProxyType

SESSIONS = {}  # sid -> read-only {"user": str, "role": str}
_EXPIRES = {}  # sid -> monotonic expiry deadline
SESSION_TTL = 3600
ROLE_RANK = {"user": 1, "admin": 2}
_log = logging.getLogger(__name__)


class SessionError(Exception):
    pass


def _purge(now):
    for sid in [s for s, exp in _EXPIRES.items() if exp <= now]:
        SESSIONS.pop(sid, None)
        _EXPIRES.pop(sid, None)


def _drop(sid):
    SESSIONS.pop(sid, None)
    _EXPIRES.pop(sid, None)


def _new_sid():
    while True:
        sid = secrets.token_hex(16)  # 32 hex chars from CSPRNG
        if sid not in SESSIONS:
            return sid


def _lookup(sid, now):
    if not isinstance(sid, str):
        raise SessionError("invalid session")
    exp = _EXPIRES.get(sid)
    if sid not in SESSIONS or exp is None:
        raise SessionError("invalid session")
    if exp <= now: