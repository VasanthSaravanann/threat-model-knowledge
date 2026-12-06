import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    
    Args:
        body (bytes): The request body.
        timestamp (int): The timestamp provided in the request.
        signature (str): The hex HMAC-SHA256 signature to verify.
        now (int): The current system time.
        
    Returns:
        bool: True if the request is authentic, False otherwise.
    """
    try:
        # 1. Prevent replay attacks: Check if timestamp is within a reasonable window (e.g., 5 minutes)
        if abs(now - timestamp) > 300:
            return False

        # 2. Construct the payload to sign: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()

        # 3. Calculate the expected HMAC-SHA256 signature
        expected_signature = hmac.new(
            SECRET, 
            payload, 
            hashlib.sha256
        ).hexdigest()

        # 4. Use constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_signature, signature)
    except Exception:
        # Fail closed on any unexpected errors
        return False