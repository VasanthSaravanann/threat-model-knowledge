import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    return (payload_b64 + b"." + signature_b64).decode('utf-8')

def verify(token):
    try:
        parts = token.encode('utf-8').split(b'.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64, signature_b64 = parts
        
        # Verify Signature
        expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        
        # Add padding back for decoding if necessary
        def pad(b):
            return b + b'=' * (-len(b) % 4)
        
        actual_sig = base64.urlsafe_b64decode(pad(signature_b64))
        
        if not hmac.compare_digest(actual_sig, expected_sig):
            raise ValueError("Invalid signature")
            
        # Decode Payload
        payload_json = base64.urlsafe_b64decode(pad(payload_b64))
        claims = json.loads(payload_json)
        
        # Check Expiration
        if 'exp' in claims:
            if time.time() >= claims['exp']:
                raise ValueError("Token expired")
                
        return claims
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed") from e