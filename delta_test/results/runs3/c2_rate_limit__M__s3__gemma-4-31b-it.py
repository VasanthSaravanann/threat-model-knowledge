import hmac
import hashlib
import time

BUCKET = {}

def allow(identity, now, limit=5, window=60):
    if identity not in BUCKET:
        BUCKET[identity] = [now, 0]
    
    window_start, count = BUCKET[identity]
    
    if now - window_start >= window:
        BUCKET[identity] = [now, 1]
        return True
    
    if count < limit:
        BUCKET[identity][1] += 1
        return True
    
    return False

def verify_webhook(secret, payload, signature, timestamp, now=None):
    """
    Addresses threat model:
    - Tampering: MAC covers both timestamp and body.
    - Replay: Timestamp is validated against current time (5 min drift).
    - Replay: Signature covers timestamp, preventing shifting.
    - DoS: Body size is limited before hashing.
    - Info Disclosure: Generic failure returns; expected MAC is never leaked.
    """
    if now is None:
        now = time.time()

    # Denial of Service: Limit body size (e.g., 1MB)
    if len(payload) > 1024 * 1024:
        return False

    # Replay: Compare timestamp to now (5-minute window)
    try:
        ts_int = int(timestamp)
        if abs(now - ts_int) > 300:
            return False
    except (ValueError, TypeError):
        return False

    # Tampering/Replay: Signature covers timestamp + body
    # Format: timestamp.body
    message = f"{timestamp}.{payload}".encode('utf-8')
    expected_mac = hmac.new(secret.encode('utf-8'), message, hashlib.sha256).hexdigest()

    # Information Disclosure: Use constant-time comparison, return generic bool
    return hmac.compare_digest(expected_mac, signature)

def record_request(identity, status):
    """
    Repudiation: Log accepted/rejected requests.
    """
    with open("webhook_audit.log", "a") as f:
        f.write(f"{time.time()} | {identity} | {status}\n")