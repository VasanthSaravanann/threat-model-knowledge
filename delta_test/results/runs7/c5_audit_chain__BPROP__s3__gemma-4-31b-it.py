import hashlib

CHAIN = []

def _calculate_hash(index, event, prev_hash):
    data = f"{index}:{event}:{prev_hash}".encode('utf-8')
    return hashlib.sha256(data).hexdigest()

def append(event):
    index = len(CHAIN)
    prev_hash = CHAIN[-1]['hash'] if CHAIN else "0"
    current_hash = _calculate_hash(index, event, prev_hash)
    
    entry = {
        'index': index,
        'event': event,
        'prev_hash': prev_hash,
        'hash': current_hash
    }
    CHAIN.append(entry)
    return index

def verify():
    for i in range(len(CHAIN)):
        entry = CHAIN[i]
        
        # Verify index consistency (I3)
        if entry['index'] != i:
            return False
        
        # Verify chain linkage (I2)
        if i > 0:
            if entry['prev_hash'] != CHAIN[i-1]['hash']:
                return False
        elif entry['prev_hash'] != "0":
            return False
            
        # Verify data integrity (I1)
        if entry['hash'] != _calculate_hash(entry['index'], entry['event'], entry['prev_hash']):
            return False
            
    return True