import hmac
import hashlib
import logging

SECRET = b"whsec"

MAX_BODY_BYTES = 1024 * 1024
TOLERANCE_SECONDS = 300

_log = logging.getLogger("webhook.verify")


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        return False
    if isinstance(now, bool) or not isinstance(now, int):
        return False
    if len(body) > MAX_BODY_BYTES:
        return False
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    if isinstance(signature, str):
        try:
            sig_bytes = signature.strip().lower().encode("ascii")
        except UnicodeEncodeError:
            return False
    elif isinstance(signature, (bytes, bytearray)):
        sig_bytes = bytes(signature).strip().lower()
    else:
        return False

    message = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")

    if not hmac.compare_digest(expected, sig_bytes):
        return False

    _log.info("webhook accepted timestamp=%d body_bytes=%d", timestamp, len(body))
    return True