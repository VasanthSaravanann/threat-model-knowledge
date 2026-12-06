import hashlib
import hmac
import logging
import re

SECRET = b"whsec"

MAX_BODY_BYTES = 1024 * 1024
MAX_TIMESTAMP_SKEW_SECONDS = 300
_SIGNATURE_RE = re.compile(r"[0-9A-Fa-f]{64}")
_TIMESTAMP_RE = re.compile(r"[0-9]{1,20}")

_log = logging.getLogger(__name__)


def _reject(reason):
    _log.warning("webhook rejected: reason=%s", reason)
    return False


def verify(body, timestamp, signature, now):
    try:
        if type(body) is not bytes:
            return _reject("body_type")
        if len(body) > MAX_BODY_BYTES:
            return _reject("body_too_large")
        if type(timestamp) is not int or type(now) is not int:
            return _reject("timestamp_type")
        if timestamp < 0 or now < 0:
            return _reject("timestamp_range")
        if not _TIMESTAMP_RE.fullmatch(str(timestamp)):
            return _reject("timestamp_format")
        if type(signature) is not str or not _SIGNATURE_RE.fullmatch(signature):
            return _reject("signature_format")

        if abs(now - timestamp) > MAX_TIMESTAMP_SKEW_SECONDS:
            return _reject("timestamp_out_of_tolerance")

        message = body + b"." + str(timestamp).encode("ascii")
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()
        provided = signature.lower()

        if not hmac.compare_digest(expected.encode("ascii"), provided.encode("ascii")):
            return _reject("signature_mismatch")

        _log.info("webhook accepted: timestamp=%d", timestamp)
        return True
    except Exception:
        _log.error("webhook verification error; failing closed")
        return False