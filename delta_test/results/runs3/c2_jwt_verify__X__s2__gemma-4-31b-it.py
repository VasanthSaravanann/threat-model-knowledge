import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"
MAX_TOKEN_SIZE = 65536  # Prevent DoS from oversized payloads

def sign(claims):
    # Ensure claims is a dict and handle JSON serialization
    payload_json = json.dumps(claims, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    # HMAC-SHA256 signature
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('ascii')}.{signature_b64.decode('ascii')}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")
    
    if len(token) > MAX_TOKEN_SIZE:
        raise ValueError("Token too large")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")

    payload_b64, signature_b64 = parts[0].encode('ascii'), parts[1].encode('ascii')

    # Recompute HMAC and compare using constant-time comparison to prevent timing attacks
    # This addresses the "never recomputes the HMAC" threat
    expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    
    try:
        # Padding for b64decode
        actual_sig = base64.urlsafe_b64decode(signature_b64 + b'=' * (-len(signature_b64) % 4))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_sig, actual_sig):
        raise ValueError("Invalid signature")

    try:
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + b'=' * (-len(payload_b64) % 4))
        claims = json.loads(payload_json)
    except Exception:
        # Generic error to prevent information disclosure of raw payload in errors
        raise ValueError("Invalid payload")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Check expiration (exp)
    # This addresses the "expired tokens still grant access" threat
    exp = claims.get('exp')
    if exp is not None:
        try:
            if time.time() > float(exp):
                raise ValueError("Token has expired")
        except (TypeError, ValueError):
            raise ValueError("Invalid exp claim")

    return claims