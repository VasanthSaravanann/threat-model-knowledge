import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary. 
    Ensures JSON is stable (sorted keys) to avoid signature mismatch.
    """
    # JSON round-trip stability
    payload_json = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    # HMAC-SHA256 for authenticity
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('utf-8')}.{sig_b64.decode('utf-8')}"

def verify(token):
    """
    Verifies the token signature and checks the 'exp' claim.
    """
    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token format")
        
        payload_b64 = parts[0].encode('utf-8')
        sig_provided_b64 = parts[1].encode('utf-8')
        
        # Re-calculate signature for verification
        expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        expected_sig_b64 = base64.urlsafe_b64encode(expected_sig).rstrip(b'=')
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(sig_provided_b64, expected_sig_b64):
            raise ValueError("Invalid signature")
            
        # Decode payload
        # Add padding back for base64 decoding
        padding = b'=' * (4 - len(payload_b64) % 4) if len(payload_b64) % 4 != 0 else b''
        payload_json = base64.urlsafe_b64decode(payload_b64 + padding)
        claims = json.loads(payload_json)
        
        # Check expiration
        exp = claims.get('exp')
        if exp is not None:
            if time.time() > exp:
                raise ValueError("Token has expired")
                
        return claims
        
    except (json.JSONDecodeError, binascii_error := (base64.binascii.Error, TypeError)):
        raise ValueError("Malformed token payload")