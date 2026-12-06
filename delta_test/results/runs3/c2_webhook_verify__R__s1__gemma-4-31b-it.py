import hmac
import hashlib

SECRET = b"whsec"
WINDOW = 300  # 5 minutes tolerance

def verify(body, timestamp, signature, now):
    """
    Verify an inbound webhook.
    """
    # Check if timestamp is within the allowed window
    if abs(now - timestamp) > WINDOW:
        return False

    # Construct the payload to sign: body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()
    
    # Compute the HMAC-SHA256 signature
    expected_signature = hmac.new(
        SECRET, 
        payload, 
        hashlib.sha256
    ).hexdigest().encode()

    # Constant-time comparison to prevent timing attacks
    return hmac.compare_digest(signature.encode() if isinstance(signature, str) else signature, expected_signature)

# If signature is passed as a hex string in the function call, 
# the logic above handles both bytes and str for the signature.
# To match the spec "signature is hex HMAC-SHA256", we treat it as a string/bytes comparison.

def verify_strict(body, timestamp, signature, now):
    if abs(now - timestamp) > WINDOW:
        return False
    
    payload = body + b"." + str(timestamp).encode()
    mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    return hmac.compare_digest(mac, signature)

# Re-assigning to match the requested function name exactly
verify = verify_strict