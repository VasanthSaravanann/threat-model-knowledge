import hmac
import hashlib
import json
import time
import base64

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary and returns a token string.
    Format: base64(json_claims).base64(signature)
    """
    # Ensure claims is a JSON-serializable object
    json_data = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(json_data).decode('utf-8').rstrip('=')
    
    # Sign the payload
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    """
    Verifies the token signature and expiration.
    Returns claims if valid, otherwise raises ValueError.
    """
    if not isinstance(token, str):
        raise ValueError("Invalid token type")

    # Bound input size to prevent DoS (e.g., 4KB)
    if len(token) > 4096:
        raise ValueError("Token too large")

    parts = token.split('.')
    if len(parts) != 2:
        raise ValueError("Invalid token format")

    payload_b64, signature_b64 = parts

    # Verify signature first (fail closed)
    expected_sig = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    
    # Decode provided signature, handling padding
    try:
        # Add padding back for base64 decoding
        missing_padding = len(signature_b64) % 4
        padded_sig_b64 = signature_b64 + ('=' * (4 - missing_padding) if missing_padding else '')
        provided_sig = base64.urlsafe_b64decode(padded_sig_b64)
    except Exception:
        raise ValueError("Invalid signature encoding")

    if not hmac.compare_digest(expected_sig, provided_sig):
        raise ValueError("Invalid token signature")

    # Decode claims
    try:
        missing_padding = len(payload_b64) % 4
        padded_payload_b64 = payload_b64 + ('=' * (4 - missing_padding) if missing_padding else '')
        json_data = base64.urlsafe_b64decode(padded_payload_b64)
        claims = json.loads(json_data)
    except Exception:
        raise ValueError("Invalid payload encoding")

    if not isinstance(claims, dict):
        raise ValueError("Claims must be a JSON object")

    # Check expiration (exp)
    exp = claims.get('exp')
    if exp is not None:
        if not isinstance(exp, (int, float)):
            raise ValueError("Invalid expiration format")
        if time.time() > exp:
            raise ValueError("Token has expired")

    return claims