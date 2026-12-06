import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary. 
    Claims are JSON-encoded, base64-encoded, and signed using HMAC-SHA256.
    """
    # JSON round-trip ensured by sort_keys
    json_data = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(json_data).decode('utf-8')
    
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    """
    Verifies the token signature and the 'exp' claim.
    """
    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64, sig_b64 = parts
        
        # Verify signature using constant-time comparison to prevent timing attacks
        expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
        actual_sig = base64.urlsafe_b64decode(sig_b64)
        
        if not hmac.compare_digest(expected_sig, actual_sig):
            raise ValueError("Invalid signature")
            
        # Decode claims
        json_data = base64.urlsafe_b64decode(payload_b64)
        claims = json.loads(json_data)
        
        # Check expiration
        exp = claims.get('exp')
        if exp is not None:
            if time.time() > exp:
                raise ValueError("Token has expired")
                
        return claims
    except Exception as e:
        # Generic error to prevent information disclosure (e.g., leaking internal parse errors)
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Authentication failed")