import hmac
import hashlib

SECRET = b"whsec"

class DuplicateNonceError(Exception):
    pass

class InvalidSignatureError(Exception):
    pass

class InvalidTimestampError(Exception):
    pass

class InvalidBodyError(Exception):
    pass

# In-memory storage for nonces to ensure at-most-once delivery
# In a production environment, this should be a persistent store like Redis
_seen_nonces = set()

def verify(body, timestamp, nonce, signature, now, window=300):
    """
    Verifies the authenticity of a webhook.
    
    :param body: bytes
    :param timestamp: int
    :param nonce: str
    :param signature: str
    :param now: int
    :param window: int (seconds allowed for timestamp drift)
    :return: bool
    :raises DuplicateNonceError: if nonce has been used
    :raises InvalidSignatureError: if signature mismatch
    :raises InvalidTimestampError: if timestamp is outside window
    :raises InvalidBodyError: if body is not bytes (as per spec requirement)
    """
    if not isinstance(body, bytes):
        raise InvalidBodyError("Body must be bytes")

    # 1. Check Timestamp Window
    if abs(now - timestamp) > window:
        raise InvalidTimestampError("Timestamp outside allowed window")

    # 2. Check Nonce Uniqueness
    if nonce in _seen_nonces:
        raise DuplicateNonceError("Nonce already used")
    
    # 3. Verify Signature
    # Construction: body + b"." + str(timestamp) + b"." + nonce.encode()
    message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    expected_signature = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        raise InvalidSignatureError("Signature mismatch")

    # If all checks pass, record the nonce and return True
    _seen_nonces.add(nonce)
    return True