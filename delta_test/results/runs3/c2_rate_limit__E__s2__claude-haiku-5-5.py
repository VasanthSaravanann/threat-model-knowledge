import logging
import math

_log = logging.getLogger(__name__)

BUCKET = {}   # identity -> [window_start, count]

_MAX_IDENTITY_LEN = 256


def _valid_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def allow(identity, now, limit=5, window=60):
    try:
        if not isinstance(identity, str) or not identity or len(identity) > _MAX_IDENTITY_LEN:
            _log.warning("rate_limit denied: invalid identity (length=%r)",
                         len(identity) if isinstance(identity, str) else None)
            return False
        if not _valid_number(now):
            _log.warning("rate_limit denied: invalid timestamp")
            return False
        if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
            _log.warning("rate_limit denied: invalid limit configuration")
            return False
        if not _valid_number(window) or window <= 0:
            _log.warning("rate_limit denied: invalid window configuration")
            return False

        entry = BUCKET.get(identity)

        if entry is None or now - entry[0] >= window:
            BUCKET[identity] = [now, 1]
            return True

        if now < entry[0]:
            _log.warning("rate_limit denied: timestamp precedes window start (length=%d)",
                         len(identity))
            return False

        if entry[1] < limit:
            entry[1] += 1
            return True

        _log.info("rate_limit exceeded (identity_length=%d, limit=%d, window=%s)",
                  len(identity), limit, window)
        return False
    except Exception:
        _log.error("rate_limit denied: internal error; failing closed")
        return False