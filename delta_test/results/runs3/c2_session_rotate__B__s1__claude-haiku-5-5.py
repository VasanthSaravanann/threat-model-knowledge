import hashlib
import logging
import secrets
import threading
import time
from types import MappingProxyType

# sid -> read-only {"user": str, "role": str}. Records are immutable mappings,
# so callers cannot alter a session in place. Only this module changes them.
SESSIONS = {}

_EXPIRES = {}  # sid -> monotonic deadline
_LOCK = threading.RLock()
SESSION_TTL = 30 * 60  # seconds of validity from creation or last privilege change

# Ordered role hierarchy. Only roles listed here can be granted.
ROLE_RANK = {"user": 1, "admin": 2}

_audit_log = logging.getLogger(__name__ + ".audit")


def _audit(event, user, sid):
    # Log a digest of the sid, never the raw bearer token.
    digest = hashlib.sha256(sid.encode("ascii")).hexdigest()[:12]
    _audit_log.info("event=%s user=%s sid_digest=%s", event, user, digest)


def _new_sid():
    # 16 random bytes from the OS CSPR