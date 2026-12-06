import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    # Serialize claims to a compact JSON string
    payload_json = json.dumps(claims, separators=(',', ':'), sort_keys=True)
    payload_b64 = base64.urlsafe_b64encode(payload_json.encode()).decode().rstrip('=')
    
    # Compute HMAC-SHA256 signature
    signature = hmac.new(KEY, payload_b64.encode(), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode().rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    if not isinstance(token, str) or '.' not in token:
        raise ValueError("Invalid token format")
    
    try:
        payload_b64, signature_b64 = token.split('.', 1)
    except ValueError:
        raise ValueError("Invalid token format")

    # Recompute signature and compare
    expected_sig = hmac.new(KEY, payload_b64.encode(), hashlib.sha256).digest()
    
    # Decode provided signature (adding padding back for b64decode)
    try:
        provided_sig = base64.urlsafe_b64decode(signature_b64 + '=' * (4 - len(signature_b64) % 4))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_sig, provided_sig):
        raise ValueError("Invalid signature")

    # Decode claims
    try:
        payload_json = base64.urlsafe_b64decode(payload_b64 + '=' * (4 - len(payload_b64) % 4))
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid payload encoding")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None:
        if time.time() > exp:
            raise ValueError("Token has expired")

    return claims