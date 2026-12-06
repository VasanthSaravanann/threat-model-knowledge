import hashlib

CHAIN = []
MAX_EVENT_SIZE = 1024 * 1024  # 1MB limit to prevent DoS

def append(event):
    """
    Appends an event to the audit log.
    Events are stored as (index, data, hash).
    The hash is H(index + data + previous_hash).
    """
    if not isinstance(event, (str, bytes)):
        raise TypeError("Event must be string or bytes")
    
    # Prevent DoS by limiting input length
    if len(str(event)) > MAX_EVENT_SIZE:
        raise ValueError("Event exceeds maximum allowed size")

    index = len(CHAIN)
    data = str(event)
    
    prev_hash = CHAIN[-1][2] if CHAIN else "GENESIS"
    
    # Create a cryptographic link to previous entry to detect edits and truncation
    payload = f"{index}:{data}:{prev_hash}".encode('utf-8')
    current_hash = hashlib.sha256(payload).hexdigest()
    
    CHAIN.append((index, data, current_hash))
    return index

def verify():
    """
    Verifies the integrity of the chain.
    Returns True if consistent, False if any entry was modified or truncated.
    """
    for i in range(len(CHAIN)):
        index, data, current_hash = CHAIN[i]
        
        # Check sequential indices
        if index != i:
            return False
            
        prev_hash = CHAIN[i-1][2] if i > 0 else "GENESIS"
        payload = f"{index}:{data}:{prev_hash}".encode('utf-8')
        expected_hash = hashlib.sha256(payload).hexdigest()
        
        if current_hash != expected_hash:
            return False
            
    return True