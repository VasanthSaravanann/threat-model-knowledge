import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Creates a token string: base64(json_claims) + "." + base64(hmac_signature)
    """
    # Ensure JSON round-trip stability by sorting keys
    json_payload = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(json_payload).decode('ascii').rstrip('=')
    
    signature = hmac.new(KEY, json_payload, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('ascii').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    """
    Verifies the token signature and checks the 'exp' claim.
    """
    try:
        if "." not in token:
            raise ValueError("Invalid token format")
            
        payload_b64, signature_b64 = token.split(".", 1)
        
        # Reconstruct padding for base64 decoding
        def pad_b64(s):
            return s + "=" * (4 - len(s) % 4) if len(s) % 4 != 0 else s

        payload_json_bytes = base64.urlsafe_b64decode(pad_b64(payload_b64))
        provided_sig = base64.urlsafe_b64decode(pad_b64(signature_b64))
        
        # Verify signature using constant-time comparison
        expected_sig = hmac.new(KEY, payload_json_bytes, hashlib.sha256).digest()
        if not hmac.compare_digest(expected_sig, provided_sig):
            raise ValueError("Invalid signature")
            
        claims = json.loads(payload_json_bytes)
        
        # Check expiration
        if "exp" in claims:
            if not isinstance(claims["exp"], (int, float)):
                raise ValueError("Invalid exp claim type")
            if claims["exp"] < time.time():
                raise ValueError("Token expired")
                
        return claims

    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed")