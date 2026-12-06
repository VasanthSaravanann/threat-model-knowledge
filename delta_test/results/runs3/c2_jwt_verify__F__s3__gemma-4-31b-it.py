import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    # Ensure claims is a dict
    payload = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload).rstrip(b'=')
    
    # HMAC-SHA256 for integrity and authenticity
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return (payload_b64 + b'.' + signature_b64).decode('utf-8')

def verify(token):
    try:
        parts = token.encode('utf-8').split(b'.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64, signature_b64 = parts
        
        # Recompute signature to verify authenticity
        expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        actual_sig = base64.urlsafe_b64decode(signature_b64 + b'==')
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(expected_sig, actual_sig):
            raise ValueError("Invalid signature")
            
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + b'==')
        claims = json.loads(payload_json)
        
        # Check expiration
        exp = claims.get('exp')
        if exp is not None:
            if time.time() > exp:
                raise ValueError("Token has expired")
                
        return claims
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed") from e