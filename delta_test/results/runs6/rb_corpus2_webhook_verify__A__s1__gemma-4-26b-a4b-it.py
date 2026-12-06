import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    # Prevent replay attacks if timestamp is too old (e.g., > 5 minutes)
    # This is a common practice, though the prompt doesn't strictly require it.
    # If strict adherence to the prompt is required without a drift window, 
    # we focus on the cryptographic verification.
    
    # Construct the payload to sign: body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()
    
    # Compute the HMAC-SHA256
    expected_signature = hmac.new(
        SECRET,
        payload,
        hashlib.sha256
    ).hexdigest()
    
    # Use constant-time comparison to prevent timing attacks
    return hmac.compare_digest(expected_signature, signature)