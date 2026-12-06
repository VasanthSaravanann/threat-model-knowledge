import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def _safe_json_loads(data):
    """
    Parses JSON with a depth check to prevent resource exhaustion 
    attacks (deep nesting).
    """
    # We use a simple recursive depth checker before passing to json.loads
    # since standard library json doesn't have a depth limit parameter.
    def check_depth(text, max_depth=100):
        depth = 0
        for char in text:
            if char in '{[':
                depth += 1
            elif char in '}]':
                depth -= 1
            if depth > max_depth:
                return False
        return True

    if not check_depth(data):
        raise ValueError("JSON depth limit exceeded")
    return json.loads(data)

def sign(claims):
    """
    Signs a claims dictionary and returns a token string.
    """
    # Ensure deterministic JSON representation for integrity
    json_bytes = json.dumps(claims, sort_keys=True).encode('utf-8')
    
    # Create HMAC-SHA256 signature
    signature = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
    
    # Encode both as base64 to create a single token string
    payload_b64 = base64.urlsafe_b64encode(json_bytes).decode('utf-8')
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    """
    Verifies the token signature and expiration.
    """
    try:
        if '.' not in token:
            raise ValueError("Invalid token format")
            
        payload_b64, sig_b64 = token.split('.', 1)
        
        # Decode payload and signature
        json_bytes = base64.urlsafe_b64decode(payload_b64)
        provided_sig = base64.urlsafe_b64decode(sig_b64)
        
        # Re-calculate signature for verification
        expected_sig = hmac.new(KEY, json_bytes, hashlib.sha256).digest()
        
        # Constant-time comparison to prevent timing attacks
        if not hmac.compare_digest(provided_sig, expected_sig):
            raise ValueError("Invalid signature")
            
        # Secure JSON parsing with depth protection
        claims = _safe_json_loads(json_bytes.decode('utf-8'))
        
        # Check expiration (exp claim)
        if 'exp' in claims:
            now = time.time()
            if now > claims['exp']:
                raise ValueError("Token expired")
                
        return claims

    except Exception as e:
        # Fail securely with a generic ValueError
        if isinstance(e, ValueError):
            raise e
        raise ValueError("Token verification failed")