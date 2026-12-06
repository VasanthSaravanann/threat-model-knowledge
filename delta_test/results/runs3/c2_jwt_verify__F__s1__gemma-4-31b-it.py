import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    # Ensure claims is a dict and handle JSON serialization consistently
    # Sorting keys prevents signature mismatch due to dictionary ordering
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':'))
    payload_b64 = base64.urlsafe_b64encode(payload_json.encode('utf-8')).decode('utf-8').rstrip('=')
    
    # Use HMAC-SHA256 to prevent length extension attacks and ensure authenticity
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    try:
        if '.' not in token:
            raise ValueError("Invalid token format")
            
        payload_b64, sig_b64 = token.split('.', 1)
        
        # Recompute signature
        expected_signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
        actual_signature = base64.urlsafe_b64decode(sig_b64 + '=' * (4 - len(sig_b64) % 4))
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(expected_signature, actual_signature):
            raise ValueError("Invalid signature")
            
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + '=' * (4 - len(payload_b64) % 4))
        claims = json.loads(payload_json)
        
        # Validate expiration
        exp = claims.get('exp')
        if exp is not None:
            if time.time() > exp:
                raise ValueError("Token has expired")
                
        return claims
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed") from e