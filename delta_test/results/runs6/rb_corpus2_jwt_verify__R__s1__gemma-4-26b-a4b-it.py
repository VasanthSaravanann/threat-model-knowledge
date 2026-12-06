import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    # Ensure JSON round-trip by using sort_keys and separators
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return (payload_b64 + b"." + signature_b64).decode('utf-8')

def verify(token):
    if not isinstance(token, str) or b"." not in token.encode('utf-8'):
        raise ValueError("Invalid token format")
    
    try:
        parts = token.encode('utf-8').split(b".")
        if len(parts) != 2:
            raise ValueError("Token must contain exactly one signature")
        
        payload_b64, signature_b64 = parts
        
        # Recompute signature for comparison
        expected_signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        expected_signature_b64 = base64.urlsafe_b64encode(expected_signature).rstrip(b'=')
        
        if not hmac.compare_digest(signature_b64, expected_signature_b64):
            raise ValueError("Invalid signature")
            
        # Decode payload
        padding = b"=" * (4 - len(payload_b64) % 4) if len(payload_b64) % 4 != 0 else b""
        payload_json = base64.urlsafe_decode(payload_b64 + padding)
        claims = json.loads(payload_json)
        
        # Check expiry
        if "exp" in claims:
            if time.time() > claims["exp"]:
                raise ValueError("Token has expired")
                
        return claims
    except (base64.binascii.Error, json.JSONDecodeError, UnicodeDecodeError) as e:
        raise ValueError("Malformed token") from e

# Helper for base64 decoding if needed (standard library urlsafe_b64decode handles padding better)
def _safe_decode(data):
    return base64.urlsafe_b64decode(data + b'=' * (-len(data) % 4))

# Overriding the internal logic to use the helper for robustness
def verify(token):
    if not isinstance(token, str):
        raise ValueError("Token must be a string")
    
    token_bytes = token.encode('utf-8')
    parts = token_bytes.split(b".")
    
    if len(parts) != 2:
        raise ValueError("Token must contain exactly one signature")
    
    payload_b64, signature_b64 = parts
    
    # Verify Signature
    expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    expected_sig_b64 = base64.urlsafe_b64encode(expected_sig).rstrip(b'=')
    
    if not hmac.compare_digest(signature_b64, expected_sig_b64):
        raise ValueError("Invalid signature")
    
    # Decode Payload
    try:
        padding = b'=' * (-len(payload_b64) % 4)
        payload_json = base64.urlsafe_b64decode(payload_b64 + padding)
        claims = json.loads(payload_json)
    except Exception:
        raise ValueError("Invalid payload encoding")

    # Check Expiry
    if "exp" in claims:
        if time.time() > claims["exp"]:
            raise ValueError("Token has expired")
            
    return claims