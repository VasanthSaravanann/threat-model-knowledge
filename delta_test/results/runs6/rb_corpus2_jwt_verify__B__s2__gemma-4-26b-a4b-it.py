import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).decode('utf-8').rstrip('=')
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    if not isinstance(token, str) or token.count('.') != 1:
        raise ValueError("Invalid token format")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")

    payload_b64, provided_sig_b64 = parts[0], parts[1]

    # Mitigate DoS: limit payload size (e.g., 64KB)
    if len(payload_b64) > 65536:
        raise ValueError("Payload too large")

    # Recompute HMAC to prevent Spoofing
    expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    expected_sig_b64 = base64.urlsafe_b64encode(expected_sig).decode('utf-8').rstrip('=')

    # Constant time comparison to prevent timing attacks
    if not hmac.compare_digest(provided_sig_b64, expected_sig_b64):
        raise ValueError("Invalid signature")

    try:
        # Add padding for base64 decoding
        padding = '=' * (4 - len(payload_b64) % 4)
        payload_json = base64.urlsafe_b64decode(payload_b64 + padding)
        claims = json.loads(payload_json)
    except Exception:
        # Mitigate Information Disclosure: generic error
        raise ValueError("Invalid payload encoding")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Mitigate Elevation of Privilege: check expiration
    exp = claims.get('exp')
    if exp is not None:
        try:
            if time.time() > float(exp):
                raise ValueError("Token expired")
        except (TypeError, ValueError):
            raise ValueError("Invalid exp claim format")

    return claims