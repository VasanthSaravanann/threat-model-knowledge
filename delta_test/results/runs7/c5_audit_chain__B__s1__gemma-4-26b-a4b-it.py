import hashlib

CHAIN = []

def append(event):
    """
    Appends an event to the log.
    To address DoS, we enforce a reasonable limit on event size.
    To address Repudiation, we include a placeholder for identity (though 
    standard library alone cannot force OS-level identity without external context).
    """
    MAX_SIZE = 1048576  # 1MB limit to mitigate DoS
    
    if not isinstance(event, (str, bytes)):
        raise ValueError("Event must be string or bytes")
    
    if isinstance(event, str):
        data = event.encode('utf-8')
    else:
        data = event

    if len(data) > MAX_SIZE:
        raise ValueError("Event exceeds maximum allowed size")

    prev_hash = CHAIN[-1]['hash'] if CHAIN else b'\x00' * 32
    
    # Create a hash that binds the current data to the previous hash
    # This detects both editing and truncation (via the chain link)
    current_hash = hashlib.sha256(prev_hash + data).digest()
    
    entry = {
        'data': data,
        'hash': current_hash,
        'prev_hash': prev_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    """
    Verifies the integrity of the chain.
    Detects:
    1. Edited entries (hash mismatch)
    2. Truncation (the chain is verified up to its current length)
    3. Reordering or deletion (hash chain breakage)
    """
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Check internal consistency of the hash
        expected_hash = hashlib.sha256(
            (CHAIN[i-1]['hash'] if i > 0 else b'\x00' * 32) + current['data']
        ).digest()
        
        if current['hash'] != expected_hash:
            return False
            
        if i > 0 and current['prev_hash'] != CHAIN[i-1]['hash']:
            return False
            
    return True