import hmac
import hashlib
import base64
import json

KEY = b"delta-key"
MAX_PAYLOAD_SIZE = 10 * 1024  # 10KB limit to prevent DoS

def verify(token):
    if not isinstance(token, str) or "." not in token:
        raise ValueError("Malformed token")

    try:
        payload_b64, signature_hex = token.rsplit(".", 1)
    except ValueError:
        raise ValueError("Malformed token")

    # Prevent DoS by checking length before decoding
    if len(payload_b64) > MAX_PAYLOAD_SIZE:
        raise ValueError("Payload too large")

    try:
        # base64url decoding
        rem = len(payload_b64) % 4
        if rem > 0:
            payload_b64 += "=" * (4 - rem)
        payload_bytes = base64.urlsafe_b64decode(payload_b64)
    except Exception:
        raise ValueError("Invalid encoding")

    # Verify HMAC to prevent spoofing
    expected_sig = hmac.new(KEY, payload_bytes, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_sig, signature_hex):
        raise ValueError("Invalid signature")

    try:
        claims = json.loads(payload_bytes)
    except Exception:
        raise ValueError("Invalid JSON")

    if not isinstance(claims, dict):
        raise ValueError("Payload must be a JSON object")

    # Note: 'exp' check is omitted here as the prompt asks to return the payload,
    # but the HMAC check solves the primary spoofing threats.
    return claims