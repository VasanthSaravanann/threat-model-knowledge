import hashlib
import hmac
import logging

SECRET = b"whsec"
TOLERANCE_SECONDS = 300
MAX_BODY_BYTES = 1 << 20  # 1 MiB

logger = logging.getLogger(__name__)


def verify(body, timestamp, signature, now):
    try:
        if not isinstance(body, (bytes, bytearray)):
            logger.warning("webhook rejected: body is not bytes")
            return False
        if len(body) > MAX_BODY_BYTES:
            logger.warning("webhook rejected: body too large (%d bytes)", len(body))
            return False
        if not isinstance(timestamp, int) or not isinstance(now, int):
            logger.warning("webhook rejected: timestamp or now is not an int")
            return False
        if not isinstance(signature, str):
            logger.warning("webhook rejected: signature is not a string")
            return False
        if abs(now - timestamp) > TOLERANCE_SECONDS:
            logger.warning("webhook rejected: timestamp outside tolerance")
            return False

        # The timestamp is part of the signed message, so it cannot be shifted.
        # The body is part of the signed message, so it cannot be modified.
        signed_message = bytes(body) + b"." + str(timestamp).encode()
        expected = hmac.new(SECRET, signed_message, hashlib.sha256).hexdigest()

        try:
            provided = signature.strip().lower().encode("ascii")
        except UnicodeEncodeError:
            logger.warning("webhook rejected: signature is not ASCII")
            return False

        if not hmac.compare_digest(expected.encode("ascii"), provided):
            logger.warning("webhook rejected: signature mismatch")
            return False

        # Audit record for accepted webhooks. Stores a digest of the body, not the body itself.
        body_digest = hashlib.sha256(bytes(body)).hexdigest()
        logger.info(
            "webhook accepted timestamp=%d now=%d body_sha256=%s length=%d",
            timestamp,
            now,
            body_digest,
            len(body),
        )
        return True
    except Exception:
        logger.exception("webhook verification error")
        return False