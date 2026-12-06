import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1024 * 1024
TOLERANCE_SECONDS = 300

_log = logging.getLogger(__name__)


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, bytes) or len(body) > MAX_BODY_BYTES:
            return False
        if not _is_int(timestamp) or not _is_int(now):
            return False

        if isinstance(signature, bytes):
            signature = signature.decode("ascii")
        if not isinstance(signature, str) or not signature:
            return False

        if abs(now - timestamp) > TOLERANCE_SECONDS:
            return False

        message = body + b"." + str(timestamp).encode()
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

        if not hmac.compare_digest(expected.encode("ascii"), signature.encode("ascii")):
            return False

        digest = hashlib.sha256(body).hexdigest()
        _log.info("webhook accepted timestamp=%d body_sha256=%s", timestamp, digest)
        return True
    except (UnicodeError, TypeError, ValueError, OverflowError):
        return False