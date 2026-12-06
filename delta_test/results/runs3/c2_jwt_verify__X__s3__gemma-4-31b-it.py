import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"
MAX_TOKEN_SIZE = 65536  # Mitigate DoS: bound payload size

def sign(claims):
    # Ensure claims is a dict and handle JSON serialization
    payload_json = json.dumps(claims, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    # HMAC-SHA256 prevents spoofing and payload swapping
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('utf-8')}.{sig_b64.decode('utf-8')}"

def verify(token):
    if not isinstance(token, str):
        raise ValueError("Invalid token format")
    
    # Mitigate DoS: Prevent decoding massive strings into memory
    if len(token) > MAX_TOKEN_SIZE:
        raise ValueError("Token too large")

    try:
        parts = token.split('.')
        if len(parts) != 2:
            raise ValueError("Invalid token structure")
        
        payload_b64_str, sig_b64_str = parts
        payload_b64 = payload_b64_str.encode('utf-8')
        
        # Recompute HMAC and use compare_digest to prevent timing attacks and spoofing
        expected_sig = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        
        # Normalize base64 padding for the signature
        actual_sig_b64 = sig_b64_str.encode('utf-8')
        actual_sig = base64.urlsafe_b64decode(actual_sig_b64 + b'=' * (4 - len(actual_sig_b64) % 4))
        
        if not hmac.compare_digest(expected_sig, actual_sig):
            raise ValueError("Invalid signature")
            
        # Decode payload
        payload_json = base64.urlsafe_b64decode(payload_b64 + b'=' * (4 - len(payload_b64) % 4))
        claims = json.loads(payload_json)
        
        if not isinstance(claims, dict):
            raise ValueError("Invalid claims object")

        # Mitigate Elevation of Privilege: Check expiration
        exp = claims.get('exp')
        if exp is not None:
            if not isinstance(exp, (int, float)):
                raise ValueError("Invalid exp claim type")
            if time.time() > exp:
                raise ValueError("Token has expired")
        
        return claims

    except (json.JSONDecodeError, base64.binascii.Error, UnicodeDecodeError):
        # Mitigate Information Disclosure: Do not return raw payload in error
        raise ValueError("Invalid token encoding")