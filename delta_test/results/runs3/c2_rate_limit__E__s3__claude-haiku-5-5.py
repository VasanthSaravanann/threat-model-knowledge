import logging
import math
import hashlib

BUCKET = {}   # identity -> [window_start, count]

MAX_IDENTITY_LENGTH = 256
MAX_TRACKED_IDENTITIES = 100000

_logger = logging.getLogger(__name__)


def _ref(identity):
    # Non-reversible short reference so raw identities never appear in logs.
    return hashlib.sha256(identity.encode("utf-8", "surrogatepass")).hexdigest()[:16]


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _prune(now, window):
    expired = [k for k, v in BUCKET.items() if now - v[0] >= window or now < v[0]]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    # Fail closed: any invalid input is denied.
    if not isinstance(identity, str) or not (1 <= len(identity) <= MAX_IDENTITY_LENGTH):
        _logger.warning("rate_limit denied: invalid identity")
        return False
    if not _is_number(now):
        _logger.warning("rate_limit denied: invalid timestamp for identity_ref=%s", _ref(identity))
        return False
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        _logger.warning("rate_limit denied: invalid limit for identity_ref=%s", _ref(identity))
        return False
    if not _is_number(window) or window <= 0:
        _logger.warning("rate_limit denied: invalid window for identity_ref=%s", _ref(identity))
        return False

    try:
        entry = BUCKET.get(identity)

        if entry is not None and now < entry[0]:
            # Clock moved backwards relative to recorded window: fail closed.
            _logger.warning("rate_limit denied: clock regression for identity_ref=%s", _ref(identity))
            return False

        if entry is None or now - entry[0] >= window:
            if entry is None and len(BUCKET) >= MAX_TRACKED_IDENTITIES:
                _prune(now, window)
                if len(BUCKET) >= MAX_TRACKED_IDENTITIES:
                    _logger.warning("rate_limit denied: tracking capacity reached")
                    return False
            entry = [now, 0]
            BUCKET[identity] = entry

        if entry[1] < limit:
            entry[1] += 1
            return True

        _logger.info("rate_limit denied: limit exceeded for identity_ref=%s", _ref(identity))
        return False
    except Exception:
        _logger.exception("rate_limit check failed; denying request")
        return False