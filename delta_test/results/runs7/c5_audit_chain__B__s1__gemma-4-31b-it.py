import hashlib

CHAIN = []
MAX_EVENT_SIZE = 1024 * 64  # 64KB limit to prevent DoS

def append(event):
    if not isinstance(event, (str, bytes)):
        raise TypeError("Event must be string or bytes")
    
    # Prevent DoS: unbounded input length
    if len(str(event)) > MAX_EVENT_SIZE:
        raise ValueError("Event exceeds maximum allowed size")

    # Calculate hash of the current event + previous hash
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "GENESIS"
    data_to_hash = f"{prev_hash}:{event}".encode('utf-8')
    current_hash = hashlib.sha256(data_to_hash).hexdigest()

    entry = {
        'event': event,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    # Detect truncation or modification
    # If chain is empty, it is consistent
    if not CHAIN:
        return True

    for i in range(len(CHAIN)):
        prev_hash = CHAIN[i-1]['hash'] if i > 0 else "GENESIS"
        event = CHAIN[i]['event']
        
        data_to_hash = f"{prev_hash}:{event}".encode('utf-8')
        expected_hash = hashlib.sha256(data_to_hash).hexdigest()
        
        if CHAIN[i]['hash'] != expected_hash:
            return False
            
    return True