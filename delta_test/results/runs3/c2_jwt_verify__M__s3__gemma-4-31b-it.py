import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary and returns a token string.
    JSON is serialized to a stable format for signing.
    """
    # Ensure claims is a dict to prevent type injection
    if not isinstance(claims, dict):
        raise ValueError("Claims must be a dictionary")
    
    # Use separators to ensure consistent JSON representation (no whitespace)
    json_payload = json.dumps(claims, sort_keys=True, separators=(',', ':')).encode('utf-8')
    
    # HMAC-SHA256 for authenticity and integrity
    signature = hmac.new(KEY, json_payload, hashlib.sha256).digest()
    
    # Encode both payload and signature as base64 to create a single string token
    # Using urlsafe_b64encode to avoid issues with transmission
    payload_b64 = base64.urlsafe_b64encode(json_payload)
    sig_b64 = base64.urlsafe_b64encode(signature)
    
    return (payload_b64 + b"." + sig_b64).decode('utf-8')

def verify(token):
    """
    Verifies the token signature and checks the expiration claim.
    Returns claims if valid, otherwise raises ValueError.
    """
    try:
        # Split token into payload and signature
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64, sig_b64 = parts[0].encode('utf-8'), parts[1].encode('utf-8')
        
        # Decode base64 components
        json_payload = base64.urlsafe_b64decode(payload_b64)
        provided_sig = base64.urlsafe_b64decode(sig_b64)
        
        # Recalculate signature to verify authenticity
        expected_sig = hmac.new(KEY, json_payload, hashlib.sha256).digest()
        
        # Use hmac.compare_digest to prevent timing attacks
        if not hmac.compare_digest(provided_sig, expected_sig):
            raise ValueError("Invalid token signature")
        
        # Parse JSON claims
        claims = json.loads(json_payload)
        if not isinstance(claims, dict):
            raise ValueError("Invalid claims format")
            
        # Check expiration (exp) claim
        # Use current UTC timestamp
        now = time.time()
        exp = claims.get('exp')
        if exp is not None:
            if not isinstance(exp, (int, float)):
                raise ValueError("exp claim must be numeric")
            if now > exp:
                raise ValueError("Token has expired")
        
        return claims
        
    except (ValueError, json.JSONDecodeError, binascii_error := (base64.binascii.Error,)):
        # Generic ValueError for all failures to avoid leaking internal state/details
        raise ValueError("Token verification failed")