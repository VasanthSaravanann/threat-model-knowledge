import hmac
import hashlib

SECRET = b"whsec"
DRIFT_WINDOW = 300

def verify(body, timestamp, signature, now):
    try:
        if abs(now - timestamp) > DRIFT_WINDOW:
            return False

        payload = body + b"." + str(timestamp).encode()
        expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

        try:
            actual_signature = bytes.fromhex(signature)
            expected_signature = bytes.fromhex(expected_hmac)
        except ValueError:
            return False

        return hmac.compare_digest(actual_signature, expected_signature)
    except Exception:
        return False