import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1024 * 1024
TOLERANCE_SECONDS = 300

_log = logging.getLogger(__name__)


def _check(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if len(body) > MAX_BODY_BYTES:
        return False
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        return False
    if isinstance(now, bool) or not isinstance(now, int):
        return False
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    if isinstance(signature, str):
        try:
            sig_bytes = signature.encode("ascii")
        except UnicodeEncodeError:
            return False
    elif isinstance(signature, (bytes, bytearray)):
        sig_bytes = bytes(signature)
    else:
        return False

    message = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")
    return hmac.compare_digest(expected, sig_bytes.lower())


def verify(body, timestamp, signature, now):
    try:
        ok = _check(body, timestamp, signature, now)
    except Exception:
        ok = False
    _log.info(
        "webhook verification %s timestamp=%s",
        "accepted" if ok else "rejected",
        timestamp if isinstance(timestamp, int) else None,
    )
    return ok