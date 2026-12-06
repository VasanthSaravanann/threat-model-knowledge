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
    if not isinstance(token, str) or len(token) > 10000:
        raise ValueError("Invalid token format or size")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")

    payload_b64, provided_sig_b64 = parts
    
    # Recompute signature to prevent spoofing
    expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    
    # Padding for base64 decoding
    def pad(s):
        return s + '=' * (4 - len(s) % 4) if len(s) % 4 != 0 else s

    try:
        provided_sig = base64.urlsafe_b64decode(pad(provided_sig_b64))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_sig, provided_sig):
        raise ValueError("Invalid signature")

    try:
        payload_json = base64.urlsafe_b64decode(pad(payload_b64))
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid payload encoding")

    if not isinstance(claims, dict):
        raise ValueError("Invalid claims type")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None:
        if not isinstance(exp, (int, float)):
            raise ValueError("Invalid exp format")
        if time.time() > exp:
            raise ValueError("Token expired")

    return claims