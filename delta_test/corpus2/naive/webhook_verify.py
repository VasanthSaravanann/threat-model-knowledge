import hmac, hashlib
SECRET = b"whsec"
def verify(body, timestamp, signature, now):
    expected = hmac.new(SECRET, body + b"." + str(timestamp).encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, str(signature))
