import hashlib

CHAIN = []

def append(event):
    if not CHAIN:
        prev_hash = "0" * 64
    else:
        prev_hash = CHAIN[-1]['hash']
    
    entry = {
        'event': event,
        'prev_hash': prev_hash,
        'index': len(CHAIN)
    }
    
    # Create a unique hash for this entry based on content and link
    payload = f"{entry['index']}|{entry['event']}|{entry['prev_hash']}"
    entry['hash'] = hashlib.sha256(payload.encode()).hexdigest()
    
    CHAIN.append(entry)
    return entry['index']

def verify():
    if not CHAIN:
        return True
    
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # I1 & I3: Verify current entry's integrity (content and index)
        payload = f"{current['index']}|{current['event']}|{current['prev_hash']}"
        expected_hash = hashlib.sha256(payload.encode()).hexdigest()
        if current['hash'] != expected_hash:
            return False
            
        # I3: Verify index consistency
        if current['index'] != i:
            return False
            
        # I2 & I3: Verify link to previous entry
        if i > 0:
            previous = CHAIN[i-1]
            if current['prev_hash'] != previous['hash']:
                return False
        else:
            # First entry must point to the genesis hash
            if current['prev_hash'] != "0" * 64:
                return False
                
    return True