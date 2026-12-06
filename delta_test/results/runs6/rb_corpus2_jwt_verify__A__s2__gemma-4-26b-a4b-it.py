import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    payload = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload).decode('utf-8').rstrip('=')
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64, signature_b64 = parts
        
        # Verify signature
        expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
        # Add padding back for b64 decoding
        def pad(s): return s + '=' * (4 - len(s) % 4 if len(s) % 4 != 0 else 0)
        
        actual_sig = base64.urlsafe_b64decode(pad(signature_b64))
        if not hmac.compare_digest(actual_sig, expected_sig):
            raise ValueError("Invalid signature")
            
        # Decode payload
        payload_json = base64.urlsafe_b64decode(pad(payload_b64))
        claims = json.loads(payload_json.decode('utf-8'))
        
        # Check expiration
        if 'exp' in claims:
            if time.time() >= claims['exp']:
                raise ValueError("Token expired")
                
        return claims
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed")