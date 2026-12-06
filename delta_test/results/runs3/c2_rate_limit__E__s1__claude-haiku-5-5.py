import logging
import math

BUCKET = {}  # identity -> [window_start, count]

_MAX_IDENTITY_LEN = 256
_MAX_TRACKED_IDENTITIES = 100000

_log = logging.getLogger(__name__)


def _valid_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _valid_identity(identity):
    return (
        isinstance(identity, str)
        and 0 < len(identity) <= _MAX_IDENTITY_LEN
    )


def _prune(now, window):
    expired = [k for k, v in BUCKET.items() if now - v[0] >= window]
    for k in expired:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    # Fail closed: any invalid input is denied without touching state.
    if not _valid_identity(identity):
        _log.warning("rate_limit: denied request with invalid identity")
        return False
    if not _valid_number(now) or not _valid_number(window) or window <= 0:
        _log.warning("rate_limit: denied request with invalid timing parameters")
        return False
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        _log.warning("rate_limit: denied request with invalid limit")
        return False

    try:
        if len(BUCKET) >= _MAX_TRACKED_IDENTITIES and identity not in BUCKET:
            _prune(now, window)
            if len(BUCKET) >= _MAX_TRACKED_IDENTITIES:
                _log.warning("rate_limit: tracking capacity reached, denying new identity")
                return False

        entry = BUCKET.get(identity)

        if entry is None or now - entry[0] >= window:
            BUCKET[identity] = [now, 1]
            return True

        if now < entry[0]:
            # Clock went backwards relative to recorded window; cannot verify.
            _log.warning("rate_limit: denied request with non-monotonic timestamp")
            return False

        if entry[1] < limit:
            entry[1] += 1
            return True

        _log.info("rate_limit: request over limit denied")
        return False
    except Exception:
        _log.error("rate_limit: internal error, denying request")
        return False