import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    # Ensure JSON is sorted for consistent signing
    payload_json = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return f"{payload_b64.decode('ascii')}.{signature_b64.decode('ascii')}"

def verify(token):
    try:
        payload_b64, signature_b64 = token.split('.')
    except ValueError:
        raise ValueError("Invalid token format")

    # Reconstruct padding for base64 decoding
    def decode_b64(data):
        missing_padding = len(data) % 4
        if missing_padding:
            data += '=' * (4 - missing_padding)
        return base64.urlsafe_b64decode(data)

    payload_bytes = decode_b64(payload_b64)
    provided_sig = decode_b64(signature_b64)
    
    # Verify signature
    expected_sig = hmac.new(KEY, payload_b64.encode('ascii'), hashlib.sha256).digest()
    if not hmac.compare_digest(provided_sig, expected_sig):
        raise ValueError("Invalid signature")

    claims = json.loads(payload_bytes)
    
    # Check expiration
    exp = claims.get('exp')
    if exp is not None and time.time() > exp:
        raise ValueError("Token has expired")
        
    return claims