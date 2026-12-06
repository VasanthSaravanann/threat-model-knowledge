import json
import hmac
import hashlib
import base64
import time

KEY = b"delta-key"

def sign(claims):
    """
    Signs a claims dictionary.
    Format: base64(json_payload).base64(hmac_signature)
    """
    # Ensure JSON round-trip consistency by sorting keys
    payload_json = json.dumps(claims, sort_keys=True).encode('utf-8')
    payload_b64 = base64.urlsafe_b64encode(payload_json).decode('utf-8').rstrip('=')
    
    signature = hmac.new(KEY, payload_json, hashlib.sha256).digest()
    signature_b64 = base64.urlsafe_b64encode(signature).decode('utf-8').rstrip('=')
    
    return f"{payload_b64}.{signature_b64}"

def verify(token):
    """
    Verifies a token string.
    Returns claims if valid and not expired, otherwise raises ValueError.
    """
    if not isinstance(token, str) or '.' not in token:
        raise ValueError("Invalid token format")

    try:
        payload_b64, signature_b64 = token.split('.', 1)
        
        # Re-add padding for base64 decoding
        def pad(s):
            return s + '=' * (-len(s) % 4)

        payload_json = base64.urlsafe_b64decode(pad(payload_b64))
        provided_sig = base64.urlsafe_b64decode(pad(signature_b64))
        
        # Verify Signature
        expected_sig = hmac.new(KEY, payload_json, hashlib.sha256).digest()
        if not hmac.compare_digest(expected_sig, provided_sig):
            raise ValueError("Invalid signature")

        # Parse Claims
        claims = json.loads(payload_json)
        if not isinstance(claims, dict):
            raise ValueError("Claims must be a JSON object")

        # Check Expiration
        exp = claims.get('exp')
        if exp is not None:
            try:
                if time.time() > float(exp):
                    raise ValueError("Token expired")
            except (TypeError, ValueError):
                raise ValueError("Invalid expiration format")

        return claims

    except Exception as e:
        # Fail closed: catch any decoding/parsing errors and raise ValueError
        if isinstance(e, ValueError) and str(e) in ["Invalid signature", "Token expired"]:
            raise e
        raise ValueError("Token verification failed")