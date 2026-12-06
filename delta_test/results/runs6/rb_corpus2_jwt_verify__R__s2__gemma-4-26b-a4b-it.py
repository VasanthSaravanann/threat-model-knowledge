import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Creates a token string: base64(json_payload).base64(signature)
    """
    payload_json = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).decode('utf-8').rstrip('=')
    
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    """
    Verifies the token signature and expiry.
    """
    if "." not in token:
        raise ValueError("Invalid token format")
    
    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token format")
    
    payload_b64, signature_b64 = parts
    
    # Recompute and compare signature
    expected_sig_bytes = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    
    # Add padding back for b64 decoding
    def pad(s):
        return s + '=' * (-len(s) % 4)
    
    provided_sig_bytes = base64.urlsafe_b64decode(pad(signature_b64))
    
    if not hmac.compare_digest(expected_sig_bytes, provided_sig_bytes):
        raise ValueError("Invalid signature")
    
    # Decode payload
    try:
        payload_json = base64.urlsafe_b64decode(pad(payload_b64))
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid payload encoding")
    
    # Check expiry
    if 'exp' in claims:
        if time.time() >= claims['exp']:
            raise ValueError("Token expired")
            
    return claims