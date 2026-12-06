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
    }
    
    # Create a hash of the current entry's content + previous hash
    # to ensure the chain is cryptographically linked
    content = f"{entry['event']}{entry['prev_hash']}".encode('utf-8')
    entry['hash'] = hashlib.sha256(content).hexdigest()
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Verify internal hash integrity
        content = f"{current['event']}{current['prev_hash']}".encode('utf-8')
        if current['hash'] != hashlib.sha256(content).hexdigest():
            return False
            
        # Verify chain linkage
        if i == 0:
            if current['prev_hash'] != "0" * 64:
                return False
        else:
            if current['prev_hash'] != CHAIN[i-1]['hash']:
                return False
                
    return True