import math
import threading

BUCKET = {}   # identity -> [window_start, count]

_LOCK = threading.Lock()
_MAX_IDENTITIES = 100000
_MAX_IDENTITY_LEN = 256
_last_sweep = None


def _check_number(name, value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def _sweep(now, window):
    # Remove stale windows and corrupt entries (window_start implausibly far in the future).
    stale = [
        k for k, (start, _count) in BUCKET.items()
        if now - start >= window or start > now + window
    ]
    for k in stale:
        del BUCKET[k]


def allow(identity, now, limit=5, window=60):
    global _last_sweep

    if not isinstance(identity, str) or not identity or len(identity) > _MAX_IDENTITY_LEN:
        raise ValueError("identity must be a non-empty str of bounded length")
    _check_number("now", now)
    _check_number("window", window)
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        raise ValueError("limit must be a non-negative int")
    if window <= 0:
        raise ValueError("window must be positive")

    with _LOCK:
        # Periodic s