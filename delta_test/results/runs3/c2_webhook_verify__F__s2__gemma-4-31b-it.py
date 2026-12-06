import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    # Prevent Replay Attacks: Verify timestamp is within a reasonable window (e.g., 5 minutes)
    # This addresses the threat of an attacker capturing and re-sending a valid request.
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload as specified: body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()
    
    # Calculate the HMAC-SHA256 signature
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Use hmac.compare_digest to prevent Timing Attacks.
    # This addresses the threat of an attacker guessing the signature byte-by-byte.
    return hmac.compare_digest(expected_signature, signature)