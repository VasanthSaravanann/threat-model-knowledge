import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    # Ensure JSON is sorted for consistent hashing
    json_bytes = json.dumps(claims, sort_keys=True).encode('utf-8')
    signature = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
    
    # Encode both parts to base64 to ensure a single string token
    payload_b64 = base64.urlsafe_b64encode(json_bytes).decode('utf-8')
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    try:
        payload_b64, sig_b64 = token.split('.')
        json_bytes = base64.urlsafe_b64decode(payload_b64)
        signature = base64.urlsafe_b64decode(sig_b64)
    except (ValueError, IndexError, base64.binascii.Error):
        raise ValueError("Invalid token format")

    # Verify signature using constant-time comparison
    expected_sig = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected_sig):
        raise ValueError("Invalid signature")

    try:
        claims = json.loads(json_bytes)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON payload")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None and time.time() > exp:
        raise ValueError("Token has expired")

    return claims