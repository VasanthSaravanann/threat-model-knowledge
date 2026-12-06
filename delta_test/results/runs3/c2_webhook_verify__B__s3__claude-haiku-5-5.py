import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1 << 20
TOLERANCE_SECONDS = 300

_log = logging.getLogger(__name__)


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if len(body) > MAX_BODY_BYTES:
        return False
    if not isinstance(timestamp, int) or isinstance(timestamp, bool):
        return False
    if not isinstance(now, int) or isinstance(now, bool):
        return False
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    if isinstance(signature, str):
        try:
            sig = signature.encode("ascii")
        except UnicodeEncodeError:
            return False
    elif isinstance(signature, (bytes, bytearray)):
        sig = bytes(signature)
    else:
        return False

    message = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")
    if not hmac.compare_digest(expected, sig):
        return False

    _log.info(
        "accepted webhook timestamp=%d body_sha256=%s",
        timestamp,
        hashlib.sha256(body).hexdigest(),
    )
    return True