import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    try:
        # Prevent replay attacks by checking timestamp window (e.g., 5 minutes)
        if abs(now - timestamp) > 300:
            return False

        # Construct the payload as defined: body + "." + timestamp_bytes
        payload = body + b"." + str(timestamp).encode()
        
        # Calculate the expected HMAC-SHA256 signature
        expected_signature = hmac.new(
            SECRET, 
            payload, 
            hashlib.sha256
        ).hexdigest().encode()

        # Use hmac.compare_digest to prevent timing attacks
        # signature is expected to be a hex string (bytes or str)
        if isinstance(signature, str):
            signature = signature.encode()

        return hmac.compare_digest(expected_signature, signature)
    except Exception:
        # Fail closed
        return False