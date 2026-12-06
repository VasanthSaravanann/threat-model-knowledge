import hmac, hashlib
SECRET = b"whsec"
WINDOW = 300
_SEEN = set()
def verify(body, timestamp, nonce, signature, now):
    if abs(int(now) - int(timestamp)) > WINDOW:
        return False
    expected = hmac.new(SECRET, body + b"." + str(timestamp).encode() + b"." + nonce.encode(),
                        hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, str(signature)):
        return False
    if nonce in _SEEN:
        return False
    _SEEN.add(nonce)
    return True
