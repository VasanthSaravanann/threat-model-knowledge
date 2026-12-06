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
# In a production environment, this should be a persistent distributed store like Redis
_seen_nonces = set()

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies the authenticity of a webhook.
    
    Args:
        body (bytes): The raw request body.
        timestamp (int): The timestamp from the header.
        nonce (str): The unique nonce from the header.
        signature (str): The hex signature from the header.
        now (int): Current Unix timestamp.

    Returns:
        bool: True if valid.

    Raises:
        DuplicateNonceError: If the nonce has been used before.
        InvalidSignatureError: If the signature does not match.
        InvalidTimestampError: If the timestamp is outside the allowed window (e.g., 5 mins).
        InvalidBodyError: If the body is malformed (not applicable here but placeholder for spec).
    """
    # 1. Check Timestamp Window (e.g., 300 seconds)
    if abs(now - timestamp) > 300:
        raise InvalidTimestampError("Timestamp outside allowed window")

    # 2. Check Nonce Uniqueness
    if nonce in _seen_nonces:
        raise DuplicateNonceError("Nonce already used")
    
    # 3. Verify Signature
    # Construct payload: body + b"." + str(timestamp) + b"." + nonce
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    expected_signature = hmac.new(
        SECRET,
        payload,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        raise InvalidSignatureError("Signature mismatch")

    # 4. Commit Nonce
    _seen_nonces.add(nonce)
    
    return True