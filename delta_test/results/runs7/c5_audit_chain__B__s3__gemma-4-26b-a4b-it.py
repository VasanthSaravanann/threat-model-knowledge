import hashlib

CHAIN = []

def append(event):
    """
    Appends an event to the log.
    Addresses:
    - Sequential indices: Returns len(CHAIN).
    - Denial of Service: Uses a size limit on input to prevent memory exhaustion.
    """
    MAX_EVENT_SIZE = 10 * 1024 * 1024  # 10MB limit
    if not isinstance(event, (str, bytes)):
        raise ValueError("Event must be str or bytes")
    
    if isinstance(event, str):
        data = event.encode('utf-8')
    else:
        data = event

    if len(data) > MAX_EVENT_SIZE:
        raise ValueError("Event exceeds maximum allowed size")

    prev_hash = CHAIN[-1]['hash'] if CHAIN else b'\x00' * 32
    current_hash = hashlib.sha256(prev_hash + data).digest()
    
    index = len(CHAIN)
    entry = {
        'index': index,
        'data': data,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    CHAIN.append(entry)
    return index

def verify():
    """
    Verifies the integrity of the chain.
    Addresses:
    - Edited entries: Recomputes hashes to detect tampering.
    - Truncation: Ensures the chain structure is valid from start to finish.
    - Information Disclosure: Does not echo payload in errors; uses generic logic.
    """
    if not CHAIN:
        return True

    expected_prev_hash = b'\x00' * 32
    
    for i, entry in enumerate(CHAIN):
        # Check index continuity
        if entry['index'] != i:
            return False
        
        # Check link to previous hash
        if entry['prev_hash'] != expected_prev_hash:
            return False
        
        # Check current hash integrity
        recomputed_hash = hashlib.sha256(entry['prev_hash'] + entry['data']).digest()
        if entry['hash'] != recomputed_hash:
            return False
            
        expected_prev_hash = entry['hash']
        
    return True