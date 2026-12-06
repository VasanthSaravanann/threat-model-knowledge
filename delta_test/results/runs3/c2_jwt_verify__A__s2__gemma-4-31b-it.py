import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    # Ensure JSON is stable for signing by sorting keys
    json_claims = json.dumps(claims, sort_keys=True).encode('utf-8')
    signature = hmac.new(KEY, json_claims, hashlib.sha256).digest()
    
    # Encode both to base64 for a single string token
    b64_claims = base64.urlsafe_b64encode(json_claims).decode('utf-8')
    b64_sig = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{b64_claims}.{b64_sig}"

def verify(token):
    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        b64_claims, b64_sig = parts
        json_claims = base64.urlsafe_b64decode(b64_claims)
        signature = base64.urlsafe_b64decode(b64_sig)
        
        # Verify signature
        expected_sig = hmac.new(KEY, json_claims, hashlib.sha256).digest()
        if not hmac.compare_digest(signature, expected_sig):
            raise ValueError("Invalid signature")
            
        claims = json.loads(json_claims.decode('utf-8'))
        
        # Check expiration
        if 'exp' in claims:
            if time.time() > claims['exp']:
                raise ValueError("Token expired")
                
        return claims
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed") from e