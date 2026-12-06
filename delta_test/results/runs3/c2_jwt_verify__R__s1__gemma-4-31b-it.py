import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    # Ensure JSON is stable for signing
    payload_json = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).decode('utf-8').rstrip('=')
    
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    if not isinstance(token, str) or '.' not in token:
        raise ValueError("Invalid token format")
    
    try:
        payload_b64, signature_b64 = token.rsplit('.', 1)
    except ValueError:
        raise ValueError("Token must contain a signature")

    # Recompute signature to verify authenticity
    expected_signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    
    # Decode provided signature (handling padding)
    try:
        provided_signature = base64.urlsafe_b64decode(signature_b64 + '=' * (4 - len(signature_b64) % 4))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_signature, provided_signature):
        raise ValueError("Invalid token signature")

    # Decode and parse claims
    try:
        payload_json = base64.urlsafe_b64decode(payload_b64 + '=' * (4 - len(payload_b64) % 4))
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid claims encoding")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None:
        if time.time() > exp:
            raise ValueError("Token has expired")

    return claims