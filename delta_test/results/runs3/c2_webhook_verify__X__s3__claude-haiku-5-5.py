import hashlib
import hmac
import logging
import re

SECRET = b"whsec"

MAX_BODY_BYTES = 1 << 20          # reject oversized bodies before hashing
MAX_AGE_SECONDS = 300             # replay window: reject timestamps older than this
MAX_FUTURE_SKEW_SECONDS = 60      # tolerate small clock skew into the future

_HEX_SHA256_RE = re.compile(r"[0-9a-f]{64}")
_audit = logging.getLogger(__name__ + ".audit")


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, (bytes, bytearray)):
            return False
        if len(body) > MAX_BODY_BYTES:
            return False

        if isinstance(timestamp, bool) or not isinstance(timestamp, int):
            return False
        if isinstance(now, bool) or not isinstance(now, int):
            return False

        if isinstance(signature, (bytes, bytearray)):
            try:
                signature = bytes(signature).decode("ascii")
            except UnicodeDecodeError:
                return False
        if not isinstance(signature, str):
            return False
        sig = signature.strip().lower()
        if not _HEX_SHA256_RE.fullmatch(sig):
            return False

        age = now - timestamp
        if age > MAX_AGE_SECONDS or age < -MAX_FUTURE_SKEW_SECONDS:
            return False

        # The MAC covers both the body and the timestamp, so neither can be altered
        # while keeping the signature valid.
        message = bytes(body) + b"." + str(timestamp).encode("ascii")
        expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, sig):
            return False
    except Exception:
        # No detail is returned