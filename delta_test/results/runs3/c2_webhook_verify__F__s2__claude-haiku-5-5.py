import hashlib
import hmac

SECRET = b"whsec"
TOLERANCE_SECONDS = 300
_DIGEST_HEX_LEN = 64  # SHA-256 digest is 32 bytes = 64 hex chars


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if not isinstance(timestamp, int) or isinstance(timestamp, bool):
        return False
    if not isinstance(now, int) or isinstance(now, bool):
        return False
    if not isinstance(signature, str):
        return False

    # Replay and clock-skew protection: reject stale and far-future timestamps.
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    # Strict signature format: exactly 64 ASCII hex characters.
    if len(signature) != _DIGEST_HEX_LEN or not all(
        c in "0123456789abcdefABCDEF" for c in signature
    ):
        return False
    try:
        provided = bytes.fromhex(signature)
    except ValueError:
        return False

    message = bytes(body) + b"." + str(timestamp).encode("ascii")
    expected = hmac.new(SECRET, message, hashlib.sha256).digest()

    # Constant-time comparison to prevent timing side channels.
    return hmac.compare_digest(expected, provided)