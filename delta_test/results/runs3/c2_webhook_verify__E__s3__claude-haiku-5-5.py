import hmac
import hashlib
import logging
import re

SECRET = b"whsec"
MAX_BODY_BYTES = 1024 * 1024
MAX_TIMESTAMP_SKEW_SECONDS = 300
_SIGNATURE_RE = re.compile(r"^[0-9a-f]{64}$")
_MAX_INT_DIGITS = 20

_log = logging.getLogger(__name__)


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, (bytes, bytearray)):
            _log.warning("webhook rejected: body is not bytes")
            return False
        if len(body) > MAX_BODY_BYTES:
            _log.warning("webhook rejected: body exceeds size limit")
            return False

        if not _is_int(timestamp) or not _is_int(now):
            _log.warning("webhook rejected: timestamp or now is not an int")
            return False
        if len(str(timestamp)) > _MAX_INT_DIGITS or len(str(now)) > _MAX_INT_DIGITS:
            _log.warning("webhook rejected: integer out of range")
            return False

        if not isinstance(signature, str) or len(signature) != 64 \
                or not _SIGNATURE_RE.fullmatch(signature):
            _log.warning("webhook rejected: malformed signature")
            return False

        if abs(now - timestamp) > MAX_TIMESTAMP_SKEW_SECONDS:
            _log.warning("webhook rejected: timestamp outside tolerance ts=%d now=%d",
                         timestamp, now)
            return False

        message = bytes(body) + b"." + str(timestamp).encode("ascii")
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

        if not hmac.compare_digest(expected.encode("ascii"), signature.encode("ascii")):
            _log.warning("webhook rejected: signature mismatch ts=%d", timestamp)
            return False

        _log.info("webhook accepted ts=%d", timestamp)
        return True
    except Exception:
        _log.error("webhook rejected: verification error")
        return False