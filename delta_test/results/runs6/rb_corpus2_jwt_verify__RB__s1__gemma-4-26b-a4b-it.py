import json
import hmac
import hashlib
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Signs the claims object.
    The token is formatted as: base64(json_payload).base64(signature)
    """
    # Ensure JSON round-trip integrity by using sort_keys and separators
    payload_json = json.dumps(claims, sort_keys=True, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).rstrip(b'=')
    
    signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).rstrip(b'=')
    
    return (payload_b64 + b'.' + signature_b64).decode('utf-8')

def verify(token):
    """
    Verifies the token integrity and expiration.
    Raises ValueError on any failure.
    """
    try:
        if not isinstance(token, str):
            raise ValueError()

        parts = token.encode('utf-8').split(b'.')
        if len(parts) != 2:
            raise ValueError()

        payload_b64, signature_b64 = parts
        
        # Re-add padding for base64 decoding
        def pad_b64(data):
            return data + b'=' * (-len(data) % 4)

        # 1. Verify Signature first using constant-time comparison
        expected_signature = hmac.new(KEY, payload_b64, hashlib.sha256).digest()
        actual_signature = pad_b64(base64.urlsafe_b64decode(pad_b64(signature_b64)))
        
        if not hmac.compare_digest(expected_signature, actual_signature):
            raise ValueError()

        # 2. Parse JSON
        payload_json = pad_b64(base64.urlsafe_b64decode(pad_b64(payload_b64)))
        
        # Protect against deep nesting/resource exhaustion via limited parsing
        # Note: Standard json module doesn't have a depth limit, but we process 
        # the bytes directly after signature verification to ensure integrity.
        claims = json.loads(payload_json)

        # 3. Check Expiration
        if 'exp' in claims:
            if not isinstance(claims['exp'], (int, float)):
                raise ValueError()
            if claims['exp'] < time.time():
                raise ValueError()

        return claims

    except Exception:
        # Fail securely with a generic ValueError
        raise ValueError("Invalid token")