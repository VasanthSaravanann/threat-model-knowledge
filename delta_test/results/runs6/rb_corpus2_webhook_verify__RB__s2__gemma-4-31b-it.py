import hmac
import hashlib

SECRET = b"whsec"
DRIFT_WINDOW = 300  # 5 minutes in seconds

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    """
    try:
        # Ensure inputs are of expected types to avoid TypeErrors leaking state
        if not isinstance(body, bytes) or not isinstance(signature, str):
            return False
        
        # Construct the payload: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()
        
        # Compute the expected HMAC-SHA256 signature
        expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
        
        # Constant-time comparison to prevent timing attacks
        is_valid_sig = hmac.compare_digest(expected_hmac, signature)
        
        # Validate timestamp drift to prevent replay attacks
        is_valid_time = abs(now - timestamp) <= DRIFT_WINDOW
        
        return is_valid_sig and is_valid_time
    except Exception:
        # Catch-all to ensure no internal state is leaked via exceptions
        return False