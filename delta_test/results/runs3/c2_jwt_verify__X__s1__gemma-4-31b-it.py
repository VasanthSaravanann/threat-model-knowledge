import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"
MAX_TOKEN_SIZE = 65536  # Prevent DoS by limiting input size

def sign(claims):
    # Ensure claims is a dict and convert to JSON
    payload_json = json.dumps(claims, separators=(',', ':'), sort_keys=True)
    payload_b64 = base64.urlsafe_b64encode(payload_json.encode()).decode().rstrip('=')
    
    # Create HMAC-SHA256 signature
    signature = hmac.new(KEY, payload_b64.encode(), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode().rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")
    
    if len(token) > MAX_TOKEN_SIZE:
        raise ValueError("Token too large")
    
    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")
    
    payload_b64, signature_b64 = parts
    
    # Recompute HMAC and verify using constant-time comparison to prevent spoofing
    expected_signature = hmac.new(KEY, payload_b64.encode(), hashlib.sha256).digest()
    
    try:
        # Add padding back for base64 decoding
        actual_signature = base64.urlsafe_b64decode(signature_b64 + '=' * (4 - len(signature_b64) % 4))
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_signature, actual_signature):
        raise ValueError("Invalid signature")
    
    try:
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + '=' * (4 - len(payload_b64) % 4))
        claims = json.loads(payload_json)
    except Exception:
        # Generic error to prevent information disclosure of raw payload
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
            raise ValueError("Invalid expiration format")
            
    return claims