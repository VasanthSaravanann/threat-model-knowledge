import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"
MAX_PAYLOAD_SIZE = 1024 * 64  # 64KB to prevent DoS

def sign(claims):
    # Ensure claims is a dict for JSON serialization
    payload_json = json.dumps(claims, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    # HMAC-SHA256 for integrity and authenticity
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('ascii')}.{signature_b64.decode('ascii')}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")

    # Prevent DoS by limiting input length
    if len(token) > MAX_PAYLOAD_SIZE * 2:
        raise ValueError("Token too long")

    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Malformed token")
        
        payload_b64 = parts[0].encode('ascii')
        provided_sig_b64 = parts[1].encode('ascii')
    except Exception:
        raise ValueError("Invalid encoding")

    # Recompute HMAC and use constant-time comparison to prevent spoofing/timing attacks
    expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    
    try:
        # Add padding back for b64decode
        provided_sig = base64.urlsafe_b64decode(provided_sig_b64 + b'=' * (-len(provided_sig_b64) % 4))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_sig, provided_sig):
        raise ValueError("Invalid signature")

    try:
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + b'=' * (-len(payload_b64) % 4))
        claims = json.loads(payload_json)
    except Exception:
        # Avoid returning raw payload in error to prevent information disclosure
        raise ValueError("Invalid payload")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Check expiration to prevent elevation of privilege
    exp = claims.get('exp')
    if exp is not None:
        try:
            if time.time() > float(exp):
                raise ValueError("Token has expired")
        except (TypeError, ValueError):
            raise ValueError("Invalid expiration claim")

    return claims