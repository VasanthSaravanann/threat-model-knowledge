import hashlib

CHAIN = []

def append(event):
    if not CHAIN:
        prev_hash = "0" * 64
    else:
        prev_hash = CHAIN[-1]['hash']
    
    entry = {
        'event': event,
        'prev_hash': prev_hash
    }
    
    # Create a hash of the current entry content to link it
    content = f"{entry['event']}{entry['prev_hash']}".encode()
    entry['hash'] = hashlib.sha256(content).hexdigest()
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Verify current hash integrity
        content = f"{current['event']}{current['prev_hash']}".encode()
        expected_hash = hashlib.sha256(content).hexdigest()
        if current['hash'] != expected_hash:
            return False
            
        # Verify link to previous
        if i > 0:
            prev = CHAIN[i-1]
            if current['prev_hash'] != prev['hash']:
                return False
        else:
            # First element must point to the initial seed
            if current['prev_hash'] != "0" * 64:
                return False
                
    return True