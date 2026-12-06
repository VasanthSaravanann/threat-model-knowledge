import hmac
import hashlib
import time

BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if identity not in BUCKET:
        BUCKET[identity] = [now, 1]
        return True
    
    start, count = BUCKET[identity]
    if now - start >= window:
        BUCKET[identity] = [now, 1]
        return True
    
    if count < limit:
        BUCKET[identity][1] += 1
        return True
    
    return False

def verify_webhook(secret, payload, signature, timestamp, max_body_size=1048576):
    # DoS: Limit body size before processing
    if len(payload) > max_body_size:
        return False, "Payload too large"

    # Replay: Compare timestamp to current time (e.g., 5 min window)
    now = time.time()
    if abs(now - float(timestamp)) > 300:
        return False, "Timestamp expired"

    # Tampering/Replay: Signature must cover both timestamp and body
    # This prevents shifting timestamps or modifying payload
    msg = f"{timestamp}.{payload}".encode('utf-8')
    expected_mac = hmac.new(secret.encode('utf-8'), msg, hashlib.sha256).hexdigest()

    # Information Disclosure: Use constant-time comparison and do not return expected MAC
    if not hmac.compare_digest(expected_mac, signature):
        return False, "Invalid signature"

    # Repudiation: In a real system, log the accepted request here
    # log_request(payload, timestamp)
    
    return True, "Success"