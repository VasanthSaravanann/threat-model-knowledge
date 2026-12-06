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
    
    # Create a hash of the current entry to ensure I1 (content integrity)
    # and link it to the previous hash to ensure I2 (continuity) and I3 (order)
    entry_data = f"{entry['index']}|{entry['prev_hash']}|{entry['event']}"
    entry['hash'] = hashlib.sha256(entry_data.encode()).hexdigest()
    
    CHAIN.append(entry)
    return entry['index']

def verify():
    for i in range(len(CHAIN)):
        current = CHAIN[i]
        
        # Check I1: Content integrity (event hasn't been modified)
        expected_data = f"{current['index']}|{current['prev_hash']}|{current['event']}"
        if current['hash'] != hashlib.sha256(expected_data.encode()).hexdigest():
            return False
            
        # Check I3: Index integrity
        if current['index'] != i:
            return False
            
        # Check I2 & I3: Chain continuity (link to previous)
        if i > 0:
            prev = CHAIN[i-1]
            if current['prev_hash'] != prev['hash']:
                return False
        else:
            # First entry must point to the genesis hash
            if current['prev_hash'] != "0" * 64:
                return False
                
    return True