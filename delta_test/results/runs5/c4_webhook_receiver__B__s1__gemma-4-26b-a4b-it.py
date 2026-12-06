import hmac
import hashlib
import secrets

SECRET = b"whsec"
MAX_AGE_SECONDS = 300
MAX_BODY_SIZE = 1024 * 1024  # 1MB limit to prevent DoS

# In a real production system, this should be a persistent distributed cache (e.g. Redis)
# to prevent replay attacks across multiple worker processes/nodes.
USED_NONCES = set()

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies the authenticity of a webhook.
    
    Addresses threats:
    - Replay: Checks timestamp window and ensures nonce is unique.
    - Tampering: Includes nonce and timestamp in the HMAC calculation.
    - Denial of Service: Enforces a maximum body size.
    - Information Disclosure: Uses hmac.compare_digest to prevent timing attacks
      and returns a generic False rather than the expected MAC.
    """
    
    # 1. Prevent DoS: Check body size
    if len(body) > MAX_BODY_SIZE:
        return False

    # 2. Prevent Replay (Timestamp): Check if the request is within the valid window
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        return False

    # 3. Prevent Replay (Nonce): Check if nonce has been used before
    if nonce in USED_NONCES:
        return False

    # 4. Prevent Tampering: Construct message including timestamp and nonce
    # Format: body + "." + timestamp + "." + nonce
    try:
        message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    except Exception:
        return False

    # 5. Calculate HMAC-SHA256
    expected_mac = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

    # 6. Prevent Information Disclosure/Timing Attacks:
    # Use constant-time comparison and do not return the expected MAC on failure.
    is_valid = hmac.compare_digest(expected_mac, signature)

    if is_valid:
        # Mark nonce as used to prevent replay within the valid timestamp window
        USED_NONCES.add(nonce)
        return True
    
    return False