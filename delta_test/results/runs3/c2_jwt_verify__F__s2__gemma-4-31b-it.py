import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    # Ensure claims is a dict
    payload = json.dumps(claims, sort_keys=True).encode('utf-8')
    # Use HMAC-SHA256 for authenticity and integrity
    signature = hmac.new(KEY, payload, hashlib.sha256).digest()
    
    # Encode both to base64 to ensure a single string token
    # Using urlsafe_b64encode to avoid character issues in transport
    payload_b64 = base64.urlsafe_b64encode(payload).decode('utf-8')
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    try:
        if '.' not in token:
            raise ValueError("Invalid token format")
        
        payload_b64, sig_b64 = token.split('.', 1)
        
        payload = base64.urlsafe_b64decode(payload_b64)
        provided_sig = base64.urlsafe_b64decode(sig_b64)
        
        # Recalculate signature to verify integrity
        expected_sig = hmac.new(KEY, payload, hashlib.sha256).digest()
        
        # Use compare_digest to prevent timing attacks
        if not hmac.compare_digest(provided_sig, expected_sig):
            raise ValueError("Invalid signature")
            
        claims = json.loads(payload.decode('utf-8'))
        
        # Check expiration claim (exp)
        if 'exp' in claims:
            # Handle potential type errors if exp is not a number
            try:
                if time.time() > float(claims['exp']):
                    raise ValueError("Token has expired")
            except (TypeError, ValueError):
                raise ValueError("Invalid expiration format")
                
        return claims
        
    except (json.JSONDecodeError, base64.binascii.Error) as e:
        raise ValueError(f"Malformed token: {e}")