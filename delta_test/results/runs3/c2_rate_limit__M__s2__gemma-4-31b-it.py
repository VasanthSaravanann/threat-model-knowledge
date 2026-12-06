import hmac
import hashlib
import time
import logging

BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if identity not in BUCKET:
        BUCKET[identity] = [now, 0]
    
    start, count = BUCKET[identity]
    
    if now - start >= window:
        BUCKET[identity] = [now, 1]
        return True
    
    if count < limit:
        BUCKET[identity][1] += 1
        return True
    
    return False

def verify_webhook(payload, signature, timestamp, secret, max_body_size=1048576):
    # DoS: Limit body size before processing
    if len(payload) > max_body_size:
        return False

    # Replay: Compare timestamp to current time (allow 5 min drift)
    now = time.time()
    if abs(now - float(timestamp)) > 300:
        return False

    # Tampering/Replay: Signature must cover both timestamp and body
    # Using a separator to prevent concatenation attacks
    msg = f"{timestamp}|{payload}".encode('utf-8')
    expected_mac = hmac.new(secret, msg, hashlib.sha256).digest()
    
    # Information Disclosure: Use constant-time comparison, do not return expected MAC
    if not hmac.compare_digest(hmac.new(secret, msg, hashlib.sha256).digest(), 
                                 bytes.fromhex(signature) if signature else b''):
        return False

    # Repudiation: Record accepted request
    logging.info(f"Accepted webhook: timestamp={timestamp}")
    return True