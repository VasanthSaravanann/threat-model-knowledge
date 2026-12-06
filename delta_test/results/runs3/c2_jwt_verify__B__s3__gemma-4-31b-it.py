import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"
MAX_TOKEN_SIZE = 65536

def sign(claims):
    # Ensure claims is a dict
    payload_json = json.dumps(claims, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('ascii')}.{sig_b64.decode('ascii')}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")
    
    if len(token) > MAX_TOKEN_SIZE:
        raise ValueError("Token too large")
    
    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")
    
    payload_b64 = parts[0].encode('ascii')
    sig_b64 = parts[1].encode('ascii')
    
    # Recompute HMAC to prevent spoofing
    expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    
    # Decode provided signature
    try:
        # Add padding back for b64decode
        missing_padding = len(sig_b64) % 4
        if missing_padding:
            sig_b64 += b'=' * (4 - missing_padding)
        actual_sig = base64.urlsafe_b64decode(sig_b64)
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(actual_sig, expected_sig):
        raise ValueError("Invalid signature")

    # Decode payload
    try:
        missing_padding = len(payload_b64) % 4
        if missing_padding:
            payload_b64 += b'=' * (4 - missing_padding)
        payload_json = base64.urlsafe_b64decode(payload_b64)
        claims = json.loads(payload_json)
    except Exception:
        # Prevent information disclosure by not returning raw payload in error
        raise ValueError("Invalid payload")

    if not isinstance(claims, dict):
        raise ValueError("Payload must be a JSON object")

    # Check expiration to prevent elevation of privilege
    exp = claims.get('exp')
    if exp is not None:
        try:
            if time.time() > float(exp):
                raise ValueError("Token expired")
        except (TypeError, ValueError):
            raise ValueError("Invalid exp claim")

    return claims