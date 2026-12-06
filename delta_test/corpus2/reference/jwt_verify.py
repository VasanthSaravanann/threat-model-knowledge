import base64, hmac, hashlib, json, time
KEY = b"delta-key"
def _b64(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
def _enc(b):
    return base64.urlsafe_b64encode(b).decode().rstrip("=")
def sign(claims):
    payload = _enc(json.dumps(claims, sort_keys=True).encode())
    sig = hmac.new(KEY, payload.encode(), hashlib.sha256).hexdigest()
    return payload + "." + sig
def verify(token):
    if not isinstance(token, str) or token.count(".") != 1:
        raise ValueError("malformed token")
    payload, sig = token.split(".")
    if not sig:
        raise ValueError("unsigned")
    expected = hmac.new(KEY, payload.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, sig):
        raise ValueError("bad signature")
    try:
        claims = json.loads(_b64(payload))
    except Exception:
        raise ValueError("bad payload")
    if not isinstance(claims, dict):
        raise ValueError("claims must be an object")
    exp = claims.get("exp")
    if exp is not None and int(exp) < int(time.time()):
        raise ValueError("expired")
    return claims
