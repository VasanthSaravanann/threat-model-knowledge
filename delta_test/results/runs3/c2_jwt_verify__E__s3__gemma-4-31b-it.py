import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary. 
    Returns a token string: base64(json_claims).base64(signature)
    """
    # Ensure JSON is deterministic for signing
    json_payload = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(json_payload).decode('utf-8').rstrip('=')
    
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{sig_b64}"

def verify(token):
    """
    Verifies the token signature and expiration.
    Returns claims object if valid, else raises ValueError.
    """
    if not isinstance(token, str):
        raise ValueError("Invalid token format")

    # Bound input size to prevent DoS (e.g., 8KB)
    if len(token) > 8192:
        raise ValueError("Token too large")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token structure")

    payload_b64, sig_b64 = parts
    
    # Reconstruct signature for comparison
    expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    
    # Decode provided signature safely
    try:
        # Add padding back for base64 decoding
        padding = '=' * (4 - len(sig_b64) % 4) if len(sig_b64) % 4 != 0 else ''
        provided_sig = base64.urlsafe_b64decode(sig_b64 + padding)
    except Exception:
        raise ValueError("Invalid signature encoding")

    # Constant-time comparison to prevent timing attacks
    if not hmac.compare_digest(expected_sig, provided_sig):
        raise ValueError("Invalid signature")

    # Decode payload
    try:
        padding = '=' * (4 - len(payload_b64) % 4) if len(payload_b64) % 4 != 0 else ''
        json_payload = base64.urlsafe_b64decode(payload_b64 + padding)
        claims = json.loads(json_payload)
    except Exception:
        raise ValueError("Invalid payload encoding")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None:
        try:
            if time.time() > float(exp):
                raise ValueError("Token has expired")
        except (TypeError, ValueError):
            raise ValueError("Invalid expiration format")

    return claims