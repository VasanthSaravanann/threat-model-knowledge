import hmac
import hashlib
import struct
import time
import base64

_used_tokens = {}

def get_current_time_step():
    return int(time.time()) // 30

def _validate_inputs(secret, token):
    if not isinstance(secret, str) or not secret:
        raise ValueError("Secret must be non-empty string")
    if not isinstance(token, str):
        raise TypeError("Token must be string")
    if len(token) != 6 or not token.isdigit():
        raise ValueError("Token must be 6-digit numeric string")

def _generate_totp(secret_bytes, time_step):
    msg = struct.pack('>Q', time_step)
    dig = hmac.new(secret_bytes, msg, hashlib.sha1).digest()
    offset = dig[-1] & 0x0F
    code = struct.unpack('>I', dig[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(code % 1000000).zfill(6)

def record_usage(secret, token):
    _validate_inputs(secret, token)
    if secret not in _used_tokens:
        _used_tokens[secret] = set()
    _used_tokens[secret].add(token)

def verify_totp(secret, token, window):
    if not isinstance(secret, str) or not isinstance(token, str):
        raise TypeError("secret and token must be strings")
    if not secret:
        raise ValueError("secret must be non-empty")
    if len(token) != 6 or not token.isdigit():
        raise ValueError("token must be 6 digits")
    if secret in _used_tokens and token in _used_tokens[secret]:
        return False
    try:
        secret_bytes = base64.b32decode(secret.upper() + '=' * (-len(secret) % 8))
    except Exception:
        return False
    current_step = get_current_time_step()
    for step in range(current_step - window, current_step + window + 1):
        expected = _generate_totp(secret_bytes, step)
        if hmac.compare_digest(expected, token):
            record_usage(secret, token)
            return True
    return False
