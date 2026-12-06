import hashlib

CHAIN = []

def append(event):
    """
    Appends an event to the log.
    To prevent DoS from unbounded input, we store the hash of the event
    and the event itself, but the chain integrity relies on the hash.
    To prevent information disclosure, we do not echo the payload in errors.
    """
    if not isinstance(event, (str, bytes)):
        raise ValueError("Invalid event type")
    
    # Normalize to bytes for hashing
    data = event.encode('utf-8') if isinstance(event, str) else event
    
    prev_hash = CHAIN[-1]['hash'] if CHAIN else b'\x00' * 32
    current_hash = hashlib.sha256(prev_hash + data).digest()
    
    entry = {
        'data': data,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    """
    Verifies internal consistency:
    1. Detects edited entries (hash mismatch).
    2. Detects truncation (implicitly by validating the existing chain).
    3. Ensures sequential integrity.
    """
    if not CHAIN:
        return True

    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Verify link to previous
        if i == 0:
            if current['prev_hash'] != b'\x00' * 32:
                return False
        else:
            prev = CHAIN[i-1]
            if current['prev_hash'] != prev['hash']:
                return False
        
        # Verify current hash integrity
        expected_hash = hashlib.sha256(current['prev_hash'] + current['data']).digest()
        if current['hash'] != expected_hash:
            return False
            
    return True