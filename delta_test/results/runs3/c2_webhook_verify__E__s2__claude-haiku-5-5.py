import hashlib
import hmac
import logging
import re

SECRET = b"whsec"
MAX_BODY_BYTES = 1 << 20
TOLERANCE_SECONDS = 300
_SIG_RE = re.compile(r"[0-9a-fA-F]{64}")
_log = logging.getLogger(__name__)


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _check(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return "invalid_body_type"
    if len(body) > MAX_BODY_BYTES:
        return "body_too_large"
    if not _is_int(timestamp) or not _is_int(now):
        return "invalid_timestamp_type"
    if not isinstance(signature, str) or _SIG_RE.fullmatch(signature) is None:
        return "invalid_signature_format"
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return "timestamp_out_of_tolerance"

    payload = bytes(body) + b"." + str(timestamp).encode("ascii")
    expected = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature.lower()):
        return "signature_mismatch"
    return None


def verify(body, timestamp, signature, now):
    try:
        reason = _check(body, timestamp, signature, now)
    except Exception:
        reason = "verification_error"

    if reason is None:
        _log.info("webhook verification succeeded")
        return True

    _log.warning("webhook verification failed: %s", reason)
    return False