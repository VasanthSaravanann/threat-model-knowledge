import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1024 * 1024
MAX_SKEW_SECONDS = 300

_log = logging.getLogger(__name__)


def _identifier(signature):
    # Stable, non-reversible reference for audit logs; never logs the raw signature or body.
    try:
        raw = str(signature).encode("utf-8", "replace")
    except Exception:
        raw = b""
    return hashlib.sha256(raw).hexdigest()[:16]


def _record(ok, reason, signature):
    _log.info(
        "webhook verification id=%s result=%s reason=%s",
        _identifier(signature),
        "accept" if ok else "reject",
        reason,
    )
    return ok


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, (bytes, bytearray)):
            return _record(False, "bad_body_type", signature)
        if len(body) > MAX_BODY_BYTES:
            return _record(False, "body_too_large", signature)
        if not _is_int(timestamp) or not _is_int(now):
            return _record(False, "bad_timestamp_type", signature)
        if not isinstance(signature, str):
            return _record(False, "bad_signature_type", signature)

        # Freshness check: reject requests outside the allowed clock skew window (replay protection).
        if abs(now - timestamp) > MAX_SKEW_SECONDS:
            return _record(False, "stale_timestamp", signature)

        # Recompute the HMAC over the exact body and timestamp; never trust the payload as-is.
        message = bytes(body) + b"." + str(timestamp).encode("ascii")
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

        try:
            provided = signature.strip().lower().encode("ascii")
        except UnicodeEncodeError:
            return _record(False, "bad_signature_encoding", signature)

        # Constant-time comparison to prevent timing attacks.
        if hmac.compare_digest(expected.encode("ascii"), provided):
            return _record(True, "ok", signature)
        return _record(False, "signature_mismatch", signature)
    except Exception:
        # Fail closed without leaking details about the input.
        return _record(False, "internal_error", signature)