import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1024 * 1024
MAX_TIMESTAMP_SKEW_SECONDS = 300

_log = logging.getLogger(__name__)


def _ref(signature):
    try:
        raw = signature.encode("utf-8", "replace")
    except Exception:
        raw = b""
    return hashlib.sha256(raw).hexdigest()[:16]


def _record(ok, reason, signature):
    _log.info("webhook verification outcome=%s reason=%s ref=%s",
              "accept" if ok else "reject", reason, _ref(signature) if isinstance(signature, str) else "none")
    return ok


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, (bytes, bytearray)):
            return _record(False, "bad_body_type", signature)
        if len(body) > MAX_BODY_BYTES:
            return _record(False, "body_too_large", signature)
        if isinstance(timestamp, bool) or not isinstance(timestamp, int):
            return _record(False, "bad_timestamp_type", signature)
        if isinstance(now, bool) or not isinstance(now, int):
            return _record(False, "bad_now_type", signature)
        if not isinstance(signature, str):
            return _record(False, "bad_signature_type", signature)
        if abs(now - timestamp) > MAX_TIMESTAMP_SKEW_SECONDS:
            return _record(False, "timestamp_out_of_window", signature)

        try:
            sig_bytes = signature.encode("ascii")
        except UnicodeEncodeError:
            return _record(False, "bad_signature_encoding", signature)

        message = bytes(body) + b"." + str(timestamp).encode()
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")

        if not hmac.compare_digest(expected, sig_bytes):
            return _record(False, "signature_mismatch", signature)

        return _record(True, "ok", signature)
    except Exception:
        return _record(False, "internal_error", signature if isinstance(signature, str) else "")