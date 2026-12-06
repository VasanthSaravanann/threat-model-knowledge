import hashlib

CHAIN = []

def append(event):
    if not CHAIN:
        prev_hash = "0" * 64
    else:
        prev_hash = CHAIN[-1]['hash']
    
    entry_data = str(event)
    current_hash = hashlib.sha256((prev_hash + entry_data).encode()).hexdigest()
    
    entry = {
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    
    CHAIN.append(entry)
    return len(CHAIN) - 1

def verify():
    if not CHAIN:
        return True
    
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Check link to previous
        if i == 0:
            if current['prev_hash'] != "0" * 64:
                return False
        else:
            previous = CHAIN[i-1]
            if current['prev_hash'] != previous['hash']:
                return False
        
        # Check integrity of current hash
        expected_hash = hashlib.sha256((current['prev_hash'] + str(current['event'])).encode()).hexdigest()
        if current['hash'] != expected_hash:
            return False
            
    return True