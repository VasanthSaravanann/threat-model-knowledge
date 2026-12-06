import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies a signed webhook request.
    """
    try:
        # 1. Bound input sizes to prevent DoS (e.g., 1MB body, 1KB headers)
        if len(body) > 1048576 or len(nonce) > 1024 or len(signature) > 64:
            return False

        # 2. Prevent replay attacks by checking timestamp freshness (e.g., 5-minute window)
        if abs(now - timestamp) > 300:
            return False

        # 3. Construct the payload for HMAC
        # Format: body + b"." + str(timestamp) + b"." + nonce.encode()
        payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()

        # 4. Calculate HMAC-SHA256
        expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

        # 5. Constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_hmac, signature)

    except Exception:
        # Fail closed: any error in processing results in a False return
        return False