import hmac, hashlib
SECRET = b"whsec"
WINDOW = 300
def verify(body, timestamp, nonce, signature, now):
    if abs(int(now) - int(timestamp)) > WINDOW:
        return False
    expected = hmac.new(SECRET, body + b"." + str(timestamp).encode() + b"." + nonce.encode(),
                        hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, str(signature))
