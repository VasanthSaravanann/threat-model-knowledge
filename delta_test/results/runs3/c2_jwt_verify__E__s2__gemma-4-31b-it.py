import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    # Ensure claims is a dict and serialize to a consistent JSON string
    # sort_keys=True ensures consistent representation for signing
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':'))
    payload_b64 = base64.urlsafe_b64encode(payload_json.encode('utf-8')).decode('utf-8').rstrip('=')
    
    signature = hmac.digest(KEY, payload_b64.encode('utf-8'), hashlib.sha256)
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")
    
    # Bound input size to prevent DoS (e.g., 4KB)
    if len(token) > 4096:
        raise ValueError("Token too large")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")

    payload_b64, sig_b64 = parts
    
    # Re-calculate signature for verification
    expected_sig = hmac.digest(KEY, payload_b64.encode('utf-8'), hashlib.sha256)
    
    # Padding recovery for base64.urlsafe_b64decode
    def decode_b64(data):
        missing_padding = len(data) % 4
        if missing_padding:
            data += '=' * (4 - missing_padding)
        return base64.urlsafe_b64decode(data)

    try:
        actual_sig = decode_b64(sig_b64)
    except Exception:
        raise ValueError("Invalid signature encoding")

    # Constant-time comparison to prevent timing attacks
    if not hmac.compare_digest(actual_sig, expected_sig):
        raise ValueError("Invalid signature")

    try:
        payload_json = decode_b64(payload_b64).decode('utf-8')
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid payload encoding")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Expiration check
    exp = claims.get('exp')
    if exp is not None:
        if not isinstance(exp, (int, float)):
            raise ValueError("Invalid exp claim type")
        if time.time() > exp:
            raise ValueError("Token has expired")

    return claims