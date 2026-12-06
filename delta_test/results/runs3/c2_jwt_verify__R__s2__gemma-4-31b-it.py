import hmac
import hashlib
import json
import base64
import time

KEY = b"delta-key"

def sign(claims):
    """
    Returns a token string for the claims.
    Format: base64(json_claims).base64(signature)
    """
    json_data = json.dumps(claims, separators=(',', ':')).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(json_data).decode('utf-8').rstrip('=')
    
    signature = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    """
    Returns the claims object if authentic, otherwise raises ValueError.
    """
    if not isinstance(token, str) or '.' not in token:
        raise ValueError("Invalid token format")

    try:
        payload_b64, signature_b64 = token.split('.', 1)
    except ValueError:
        raise ValueError("Invalid token structure")

    # Recompute signature to verify authenticity
    expected_sig_bytes = hmac.new(KEY, payload_b64.encode('utf-8'), hashlib.sha256).digest()
    expected_sig_b64 = base64.urlsafe_b64encode(expected_sig_bytes).decode('utf-8').rstrip('=')

    if not hmac.compare_digest(signature_b64, expected_sig_b64):
        raise ValueError("Invalid signature")

    # Decode payload
    try:
        # Add padding back for b64decode
        missing_padding = len(payload_b64) % 4
        padded_payload = payload_b64 + ('=' * (4 - missing_padding) if missing_padding else '')
        json_data = base64.urlsafe_b64decode(padded_payload)
        claims = json.loads(json_data)
    except Exception:
        raise ValueError("Invalid payload encoding")

    # Check expiration
    exp = claims.get('exp')
    if exp is not None:
        if time.time() > exp:
            raise ValueError("Token has expired")

    return claims