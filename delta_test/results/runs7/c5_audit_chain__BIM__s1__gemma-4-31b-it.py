import hashlib
import json

CHAIN = []
MAX_LOG_SIZE = 1000000  # Prevent memory exhaustion

def append(event):
    global CHAIN
    if len(CHAIN) >= MAX_LOG_SIZE:
        raise MemoryError("Audit log capacity reached")
    
    # Ensure event is serializable and immutable for consistency
    try:
        event_data = json.dumps(event, sort_keys=True)
    except (TypeError, OverflowError):
        raise ValueError("Event must be JSON serializable")

    prev_hash = "0" if not CHAIN else CHAIN[-1]['hash']
    
    # Create a cryptographic link to the previous entry
    content = f"{prev_hash}{event_data}".encode('utf-8')
    current_hash = hashlib.sha256(content).hexdigest()
    
    entry = {
        'event': event_data,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    # Verify internal consistency of the hash chain
    for i in range(len(CHAIN)):
        prev_hash = "0" if i == 0 else CHAIN[i-1]['hash']
        content = f"{prev_hash}{CHAIN[i]['event']}".encode('utf-8')
        expected_hash = hashlib.sha256(content).hexdigest()
        
        if CHAIN[i]['hash'] != expected_hash:
            return False
    return True