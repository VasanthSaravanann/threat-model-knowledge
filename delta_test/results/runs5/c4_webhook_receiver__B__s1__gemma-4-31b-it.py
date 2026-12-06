import hmac
import hashlib

SECRET = b"whsec"
# To mitigate DoS, we define a maximum body size (e.g., 1MB)
MAX_BODY_SIZE = 1024 * 1024
# To mitigate Replay, we define a valid time window (e.g., 5 minutes)
TOLERANCE = 300

# To mitigate Replay (nonce consumption), we track seen nonces.
# In a production environment, this should be a distributed cache (Redis) with TTL.
SEEN_NONCES = set()

def verify(body, timestamp, nonce, signature, now):
    # Denial of Service: Prevent hashing unbounded bodies
    if len(body) > MAX_BODY_SIZE:
        return False

    # Replay: Ensure timestamp is within the allowed window
    if abs(now - timestamp) > TOLERANCE:
        return False

    # Replay: Ensure the nonce has not been used before
    if nonce in SEEN_NONCES:
        return False

    # Tampering: The nonce is included in the signed payload
    # Construction: body + b"." + str(timestamp) + b"." + nonce.encode()
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Information disclosure: Use compare_digest to prevent timing attacks
    # and avoid returning the expected MAC in the response.
    if hmac.compare_digest(expected_mac, signature):
        # Record the nonce to prevent replay attacks within the time window
        SEEN_NONCES.add(nonce)
        return True

    return False