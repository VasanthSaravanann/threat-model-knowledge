import hashlib
import hmac
import logging

SECRET = b"whsec"
MAX_BODY_BYTES = 1 << 20  # 1 MiB cap on hashed payload size
TOLERANCE_SECONDS = 300   # maximum allowed clock skew / request age

logger = logging.getLogger(__name__)


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if len(body) > MAX_BODY_BYTES:
        return False
    if not _is_int(timestamp) or not _is_int(now):
        return False

    # Replay protection: reject requests outside the freshness window,
    # including timestamps shifted into the future.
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

    # The MAC covers both the body and the timestamp, so neither can be
    # altered or replayed independently.
    payload = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, payload, hashlib.sha256).hexdigest().encode()

    # Constant-time comparison; no expected value is exposed on failure.
    if not hmac.compare_digest(expected, sig):
        return False

    # Audit trail for accepted webhooks (non-repudiation). Records a digest
    # of the body rather than the body itself, and never the secret or MAC.
    logger.info(
        "webhook accepted timestamp=%d now=%d body_sha256=%s",
        timestamp,
        now,
        hashlib.sha256(bytes(body)).hexdigest(),
    )
    return True