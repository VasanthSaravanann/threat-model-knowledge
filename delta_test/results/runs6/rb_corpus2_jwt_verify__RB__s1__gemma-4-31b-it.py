import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def _safe_load_json(data):
    """
    Parses JSON with a check on nesting depth to prevent resource exhaustion.
    """
    # Since standard json.loads doesn't have a depth limit, we perform a 
    # basic check on the raw string for nested brackets.
    depth = 0
    for char in data:
        if char in '{[':
            depth += 1
        elif char in '}]':
            depth -= 1
        if depth > 100:
            raise ValueError("JSON nesting too deep")
    return json.loads(data)

def sign(claims):
    """
    Signs a claims object and returns a token string.
    """
    # Ensure strict data integrity and consistent ordering for round-tripping
    json_bytes = json.dumps(claims, sort_keys=True).encode('utf-8')
    
    # Create HMAC-SHA256 signature
    signature = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
    
    # Encode both parts to base64 for a single string token
    payload_b64 = base64.urlsafe_b64encode(json_bytes).decode('utf-8')
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    """
    Verifies the token and returns the claims object.
    """
    try:
        if '.' not in token:
            raise ValueError("Invalid token format")
            
        payload_b64, sig_b64 = token.split('.', 1)
        
        # Decode components
        json_bytes = base64.urlsafe_b64decode(payload_b64)
        provided_sig = base64.urlsafe_b64decode(sig_b64)
        
        # Recompute signature for validation
        expected_sig = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(provided_sig, expected_sig):
            raise ValueError("Invalid signature")
            
        # Parse JSON with resource exhaustion protection
        claims = _safe_load_json(json_bytes.decode('utf-8'))
        
        # Check expiration claim
        if 'exp' in claims:
            if time.time() > claims['exp']:
                raise ValueError("Token expired")
                
        return claims
        
    except Exception as e:
        # Fail securely with a generic ValueError
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Verification failed")